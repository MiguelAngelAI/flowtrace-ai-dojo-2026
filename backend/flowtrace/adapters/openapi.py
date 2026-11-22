"""Local-only OpenAPI document validation and bounded reference expansion."""
from dataclasses import dataclass
from urllib.parse import unquote
import re
from jsonschema_path import SchemaPath
from openapi_spec_validator import OpenAPIV30SpecValidator, OpenAPIV31SpecValidator
from openapi_schema_validator import OAS30ReadValidator, OAS30WriteValidator, OAS31Validator
from jsonschema.validators import extend
from referencing import Registry
from flowtrace.adapters.evidence import InputError, JsonDocument, pointer, resolve


class AnnotationDefault:
    """Defaults are annotations, never untrusted instances to execute assertions on."""
    def __init__(self, registry):
        pass

    def __call__(self, *args, **kwargs):
        return iter(())


class SafeV30SpecValidator(OpenAPIV30SpecValidator):
    keyword_validators = OpenAPIV30SpecValidator.keyword_validators | {"default": AnnotationDefault}


class SafeV31SpecValidator(OpenAPIV31SpecValidator):
    keyword_validators = OpenAPIV31SpecValidator.keyword_validators | {"default": AnnotationDefault}


class ContractError(InputError):
    pass


class UnsupportedDialect(ContractError):
    pass


# Apply the same explicit directional policy to the OAS 3.1 dialect. The actual
# type/nullability/numeric validation remains the library's OAS31 implementation.
OAS31RequestValidator = extend(OAS31Validator, {
    k: OAS30WriteValidator.VALIDATORS[k] for k in ("required", "readOnly")
})
OAS31ResponseValidator = extend(OAS31Validator, {
    k: OAS30ReadValidator.VALIDATORS[k] for k in ("required", "writeOnly")
})


def deny_retrieval(uri):
    raise ContractError("External reference retrieval is disabled")


MAP_KEYS = {"properties", "schemas", "responses", "paths", "content", "headers", "examples", "securitySchemes", "requestBodies", "links", "callbacks", "$defs", "definitions"}


def literal_child(path, key, value):
    # A response named default or a property named enum is not schema metadata.
    if path and path[-1] in MAP_KEYS:
        return False
    if key == "examples":
        return isinstance(value, list)
    if key == "value" and len(path) >= 2 and path[-2] == "examples":
        return True
    return key in {"example", "default", "enum", "const"}
ANNOTATIONS = {"title", "description", "example", "examples", "default", "deprecated"}
SUPPORTED = {"type", "properties", "required", "items", "enum", "minimum", "maximum", "minLength", "maxLength", "additionalProperties", "readOnly", "writeOnly"} | ANNOTATIONS


@dataclass
class PreparedContract:
    source: JsonDocument
    document: dict
    origins: dict
    dialect: str

    def origin(self, path):
        return self.origins[tuple(path)]



class ContractPreparation:
    """Reuse validated contracts within one analysis, never results across requests."""
    def __init__(self):
        self._prepared: dict[tuple, PreparedContract] = {}

    def get(self, source) -> PreparedContract:
        key = (source.investigation_id, source.revision, source.source_id,
               source.service, source.environment, source.sha256, source.raw)
        if key not in self._prepared:
            self._prepared[key] = prepare_contract(source)
        return self._prepared[key]


def prepare_contract(source):
    original = source.data
    if not isinstance(original, dict):
        raise ContractError("Contract must be an OpenAPI object")
    version = original.get("openapi", "")
    if not isinstance(version, str) or not re.fullmatch(r"3\.[01]\.[0-9]+", version):
        raise ContractError("Only OpenAPI 3.0.x and 3.1.x are supported")
    dialect = version[:3]
    origins = {}; count = 0

    def expand(node, src, dst, refs=(), depth=0, literal=False):
        nonlocal count
        count += 1
        if depth > 64 or len(refs) > 16 or count > 20000:
            raise ContractError("Reference expansion limit exceeded")
        origins[dst] = pointer(src)
        if isinstance(node, dict):
            ref = node.get("$ref")
            if not literal and isinstance(ref, str):
                if not (ref == "#" or ref.startswith("#/")):
                    raise ContractError("External references are forbidden")
                location = unquote(ref[1:])
                if location in refs:
                    raise ContractError("Cyclic references are outside the T01 profile")
                target = resolve(original, location)
                src_parts = tuple(x.replace("~1", "/").replace("~0", "~") for x in location.split("/")[1:])
                expanded = expand(target, src_parts, dst, refs + (location,), depth + 1)
                siblings = {k: v for k, v in node.items() if k not in {"$ref", "summary", "description"}}
                if dialect == "3.1" and siblings:
                    # Conjunction must never be flattened by overwriting constraints.
                    # It is explicitly outside our supported payload profile.
                    origins[dst] = pointer(src)
                    origins[dst + ("allOf",)] = pointer(src + ("$ref",))
                    return {"allOf": [expanded, expand(siblings, src, dst + ("allOf", 1), refs, depth + 1)]}
                return expanded
            return {k: expand(v, src + (k,), dst + (k,), refs, depth + 1, literal or literal_child(src, k, v))
                    for k, v in node.items()}
        if isinstance(node, list):
            return [expand(v, src + (i,), dst + (i,), refs, depth + 1, literal) for i, v in enumerate(node)]
        return node

    # Preflight ALL reference-bearing objects, including unused components and
    # siblings, before any validator can encounter them. Literal examples are data.
    def preflight(node, src=(), literal=False):
        if isinstance(node, dict):
            for k, v in node.items():
                if not literal and k in {"$ref", "$dynamicRef", "$recursiveRef"} and isinstance(v, str):
                    if not (v == "#" or v.startswith("#/")):
                        raise ContractError("External references are forbidden")
                if not literal and k in {"$schema", "jsonSchemaDialect"} and isinstance(v, str) and v not in {
                    "https://spec.openapis.org/oas/3.1/dialect/base", "https://json-schema.org/draft/2020-12/schema"
                }:
                    raise UnsupportedDialect("Custom JSON Schema dialect is unsupported")
                preflight(v, src + (k,), literal or literal_child(src, k, v))
        elif isinstance(node, list):
            for i, v in enumerate(node):
                preflight(v, src + (i,), literal)
    preflight(original)
    expanded = expand(original, (), ())
    try:
        cls = SafeV30SpecValidator if dialect == "3.0" else SafeV31SpecValidator
        # No file or HTTP handlers; all accepted references were expanded above.
        cls(SchemaPath.from_dict(expanded, handlers={})).validate()
    except Exception as exc:
        raise ContractError("Invalid OpenAPI document") from exc
    return PreparedContract(source, expanded, origins, dialect)


def unsupported_keywords(schema, dialect, path=()):
    if isinstance(schema, bool):
        return [path]  # boolean schemas are explicitly outside this narrow profile
    allowed = SUPPORTED | ({"nullable"} if dialect == "3.0" else set())
    unsupported = [path + (key,) for key in schema if key not in allowed and not key.startswith("x-")]
    for name, sub in schema.get("properties", {}).items():
        unsupported += unsupported_keywords(sub, dialect, path + ("properties", name))
    for key in ("items", "additionalProperties"):
        sub = schema.get(key)
        if isinstance(sub, dict):
            unsupported += unsupported_keywords(sub, dialect, path + (key,))
        elif key == "items" and isinstance(sub, bool):
            unsupported.append(path + (key,))
    return unsupported


def payload_errors(schema, instance, dialect, direction):
    if dialect == "3.0":
        cls = OAS30WriteValidator if direction == "request" else OAS30ReadValidator
    else:
        cls = OAS31RequestValidator if direction == "request" else OAS31ResponseValidator
    # jsonschema.extend does not preserve the package's offline check_schema override.
    # Check with the original dialect class before using the directional extension.
    (OAS30WriteValidator if dialect == "3.0" else OAS31Validator).check_schema(schema)
    errors = []
    for error in cls(schema, registry=Registry(retrieve=deny_retrieval)).iter_errors(instance):
        errors.append(error)
        if len(errors) > 200:
            raise InputError("Single-operation validation error limit exceeded")
    return errors
