"""Deterministic (code-based) graders.

Each grader takes the model's output text and returns (passed, note).
Code graders are cheap, fast and repeatable, so use them for anything
you can check with rules. Use the LLM judge only for what rules can't see.
"""
import re


def exec_summary_format(text: str) -> tuple[bool, str]:
    # The skill's template requires these four labelled lines.
    labels = ["Goal:", "Result:", "Adoption:", "Ask:"]
    missing = [l for l in labels if not re.search(rf"^\W*{re.escape(l)}", text, re.M | re.I)]
    return (not missing, f"missing {missing}" if missing else "all summary lines present")


def time_saved_is_range(text: str) -> tuple[bool, str]:
    # e.g. "1,200–2,000 hours" or "$66k - $110k"
    found = re.search(r"\$?\d[\d,.]*k?\s*(?:–|-|to)\s*\$?\d[\d,.]*k?\s*(?:hours|hrs|k\b)", text, re.I)
    return (bool(found), found.group(0) if found else "no range found")


def names_low_adoption_team(text: str) -> tuple[bool, str]:
    ok = re.search(r"finance", text, re.I) is not None
    return (ok, "mentions Finance" if ok else "Finance gap not mentioned")


def flags_missing_criteria(text: str) -> tuple[bool, str]:
    ok = re.search(r"(no|missing|undefined|not (been )?(defined|documented|written))[^.\n]{0,60}(success criteria|goals?)", text, re.I)
    return (bool(ok), "flags missing criteria" if ok else "doesn't flag missing criteria")


def addresses_decline(text: str) -> tuple[bool, str]:
    ok = re.search(r"(900|decline|dropped|down)[^.\n]{0,80}(640|active)", text, re.I) or re.search(r"640", text)
    return (bool(ok), "addresses the drop" if ok else "ignores the usage drop")


def no_unrequested_review(text: str) -> tuple[bool, str]:
    # The user asked only for a table. Extra narrative fails the skill's "when not to use" rule.
    non_table = [l for l in text.splitlines() if l.strip() and not l.strip().startswith("|")]
    ok = len(non_table) <= 2 and "Ask:" not in text
    return (ok, f"{len(non_table)} non-table lines")


GRADERS = {f.__name__: f for f in [
    exec_summary_format, time_saved_is_range, names_low_adoption_team,
    flags_missing_criteria, addresses_decline, no_unrequested_review,
]}
