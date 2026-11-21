"""Bounded in-memory JSON snapshots and verifiable RFC 6901 evidence."""
from dataclasses import dataclass
import hashlib
import json
import math
import re
from flowtrace.domain.models import EvidenceRef

MAX_BYTES = 10 * 1024 * 1024
MAX_DEPTH = 32
MAX_NODES = 50000


class InputError(ValueError):
    """Safe diagnostic: never include raw input values."""


def canonical(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def identifier(*parts):
    return digest(parts)[:32]


def pointer(parts):
    return "".join("/" + str(x).replace("~", "~0").replace("/", "~1") for x in parts)


def resolve(document, location):
    if not isinstance(location, str) or (location and not location.startswith("/")):
        raise InputError("Invalid JSON pointer")
    node = document
    for token in location.split("/")[1:]:
        if re.search(r"~(?![01])", token):
            raise InputError("Invalid JSON pointer escape")
        key = token.replace("~1", "/").replace("~0", "~")
        try:
            if isinstance(node, list):
                if not re.fullmatch(r"0|[1-9][0-9]*", key):
                    raise InputError("Invalid array pointer")
                node = node[int(key)]
            elif isinstance(node, dict):
                node = node[key]
            else:
                raise InputError("Pointer does not resolve")
        except (KeyError, IndexError, ValueError) as exc:
            raise InputError("Pointer does not resolve") from exc
    return node


def _pairs(items):
    obj = {}
    for k, v in items:
        if k in obj:
            raise InputError("Duplicate JSON key")
        obj[k] = v
    return obj


def parse_json(raw):
    if not isinstance(raw, bytes) or len(raw) > MAX_BYTES:
        raise InputError("Expected bounded UTF-8 JSON bytes")
    def reject_constant(value):
        raise InputError("Non-finite JSON number")
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs, parse_constant=reject_constant)
        stack = [(data, 0)]; count = 0
        while stack:
            node, depth = stack.pop(); count += 1
            if depth > MAX_DEPTH or count > MAX_NODES:
                raise InputError("JSON structural limit exceeded")
            if isinstance(node, float) and not math.isfinite(node):
                raise InputError("Non-finite JSON number")
            if isinstance(node, dict):
                stack.extend((x, depth + 1) for x in node.values())
            elif isinstance(node, list):
                stack.extend((x, depth + 1) for x in node)
        canonical(data)  # rejects malformed surrogate strings, too
        return data
    except InputError:
        raise
    except (UnicodeError, RecursionError, ValueError) as exc:
        raise InputError("Invalid UTF-8 JSON") from exc


@dataclass(frozen=True)
class JsonDocument:
    raw: bytes
    source_id: str
    investigation_id: str
    revision: int
    service: str
    environment: str

    def __post_init__(self):
        if type(self.revision) is not int or self.revision < 1:
            raise InputError("Invalid revision")
        if not all(isinstance(x, str) and x for x in (self.source_id, self.investigation_id, self.service, self.environment)):
            raise InputError("Missing source binding")
        parse_json(self.raw)

    @property
    def data(self):
        # Each caller receives a fresh value, never mutable shared source state.
        return parse_json(self.raw)

    @property
    def sha256(self):
        return hashlib.sha256(self.raw).hexdigest()

    def evidence(self, location="", availability="complete"):
        excerpt = resolve(self.data, location)
        return EvidenceRef(
            evidence_id=identifier(self.investigation_id, self.revision, self.source_id, self.sha256, location, availability),
            investigation_id=self.investigation_id, revision=self.revision,
            source_id=self.source_id, source_sha256=self.sha256,
            locator=location, excerpt_sha256=digest(excerpt), availability=availability,
        )


def resolve_evidence(reference, sources):
    source = sources.get(reference.source_id)
    if source is None or (source.investigation_id, source.revision, source.sha256) != (
        reference.investigation_id, reference.revision, reference.source_sha256
    ):
        raise InputError("Evidence source, case, revision or digest mismatch")
    expected = source.evidence(reference.locator, reference.availability)
    if expected != reference:
        raise InputError("Evidence locator or excerpt digest mismatch")
    return resolve(source.data, reference.locator)
