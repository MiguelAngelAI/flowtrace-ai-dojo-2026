"""Versioned conservative redaction in memory, before any storage adapter call.

Not universal PII detection. Callers must supply pointers for unrecognized secrets.
Schema property names are definitions, not captured credential values.
"""
import re
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit, unquote
from flowtrace.adapters.evidence import pointer, InputError
from flowtrace.adapters.openapi import literal_child, MAP_KEYS

POLICY = "flowtrace-redaction-1"
SECRET_KEYS = {
    "authorization", "proxyauthorization", "cookie", "setcookie", "password", "passwd",
    "secret", "clientsecret", "token", "accesstoken", "refreshtoken", "idtoken",
    "apikey", "xapikey", "card", "cardnumber", "creditcard", "cvv", "cvc", "pan",
}


def sensitive(key):
    return re.sub(r"[^a-z0-9]", "", key.lower()) in SECRET_KEYS


def text(value):
    value = re.sub(r"([?&])([^=&?#]+)=([^&#]*)", lambda m: m[1] + m[2] + "=" + ("[REDACTED]" if sensitive(unquote(m[2])) else m[3]), value)
    # Consume each key span once; an incomplete key is unavailable too.
    pieces, cursor = [], 0
    begin_pattern = re.compile(r"-----BEGIN [^-]*PRIVATE KEY-----", re.I)
    end_pattern = re.compile(r"-----END [^-]*PRIVATE KEY-----", re.I)
    while (start := begin_pattern.search(value, cursor)):
        begin = start.start()
        end = end_pattern.search(value, start.end())
        pieces.extend((value[cursor:begin], "[REDACTED]"))
        if end is None:
            cursor = len(value)
            break
        cursor = end.end()
    value = "".join(pieces) + value[cursor:]
    value = re.sub(r"(?i)\b(?:Bearer|Basic)\s+[a-z0-9+/=_\-.]+", "[REDACTED]", value)
    value = re.sub(r"(?i)\b(?:password|passwd|token|api[_-]?key|secret|card[_-]?number|cvv)\s*[:=]\s*[^\s&,;]+", "[REDACTED]", value)
    # URLs are never fetched. Remove embedded credentials and sensitive query values.
    def clean_url(match):
        try:
            parts = urlsplit(match.group())
            host = parts.netloc.rsplit("@", 1)[-1]
            query = urlencode([(k, "[REDACTED]" if sensitive(k) else text(v)) for k, v in parse_qsl(parts.query, keep_blank_values=True)])
            return urlunsplit((parts.scheme, host, parts.path, query, ""))
        except ValueError:
            return "[REDACTED]"
    return re.sub(r"https?://[^\s\"<>]+", clean_url, value)


def redact(document, configured=(), *, contract=False):
    for loc in configured:
        if text(loc) != loc or (loc and not loc.startswith("/")) or re.search(r"~(?![01])", loc) or len(loc) > 1000:
            raise InputError("Invalid redaction pointer")
    paths = []
    def walk(node, parts=(), literal=not contract):
        loc = pointer(parts)
        if loc in configured:
            paths.append(loc)
            return None
        if isinstance(node, dict):
            result = {}
            for key, value in node.items():
                child = parts + (key,)
                child_literal = literal or literal_child(parts, key, value) or (
                    key.startswith("x-") and (not parts or parts[-1] not in MAP_KEYS))
                if literal and sensitive(key):
                    result[key] = None
                    paths.append(pointer(child))
                else:
                    # Reject secret-bearing keys: renaming would corrupt evidence pointers.
                    if text(key) != key:
                        raise InputError("Sensitive object key is not supported")
                    result[key] = walk(value, child, child_literal)
            return result
        if isinstance(node, list):
            return [walk(x, parts + (i,), literal) for i, x in enumerate(node)]
        if isinstance(node, str):
            cleaned = text(node)
            if cleaned != node:
                paths.append(loc)
            return cleaned
        return node
    return walk(document), sorted(set(paths))


def contract_annotation(document, location):
    """Whether a pointer lies in non-asserting metadata (not a similarly named property)."""
    node, parts = document, ()
    for escaped in location.split("/")[1:]:
        key = escaped.replace("~1", "/").replace("~0", "~")
        if isinstance(node, dict):
            if (not parts or parts[-1] not in MAP_KEYS) and (
                key in {"example", "examples", "default", "description", "summary", "title"} or key.startswith("x-")):
                return True
            node = node[key]
        elif isinstance(node, list):
            node = node[int(key)]
        else:
            return False
        parts += (key,)
    return False
