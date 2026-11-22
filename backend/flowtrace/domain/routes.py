"""Linear segment matching; placeholders consume nonempty, slash-free text."""
import re


def route_matches(path: str, template: str) -> bool:
    values, patterns = path.split("/"), template.split("/")
    if len(values) != len(patterns):
        return False
    for value, pattern in zip(values, patterns):
        literals = re.split(r"\{[^{}]+\}", pattern)
        if len(literals) == 1:
            if value != pattern:
                return False
            continue
        if not value.startswith(literals[0]):
            return False
        cursor = len(literals[0])
        for literal in literals[1:-1]:
            position = value.find(literal, cursor + 1)
            if position < 0:
                return False
            cursor = position + len(literal)
        suffix = literals[-1]
        if not value.endswith(suffix) or len(value) - len(suffix) < cursor + 1:
            return False
    return True
