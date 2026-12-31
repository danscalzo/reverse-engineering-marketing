"""Check that a report follows the evidence rules. Reads local files only, changes nothing.

It checks FORM (every claim points to a ledger entry), not TRUTH: a report can pass and still be wrong.
Works in any report language, as long as the IDs (E01) and class words (OBSERVED...) stay in English.

Usage: python3 check_report.py report.md [--evidence <subject>-evidence/]
Exit code: 0 = no errors, 1 = errors found, 2 = file cannot be checked.
"""

import argparse
import pathlib
import re
import sys

CLASSES = ("OBSERVED", "DERIVED", "INFERRED", "UNKNOWN")
ID = re.compile(r"\bE\d{2,3}\b")
RANGE = re.compile(r"\bE(\d{2,3})\s*[-–]\s*E(\d{2,3})\b")
PLACEHOLDER = re.compile(r"<(?!https?:|br\b|/|!)[^<>\n]{3,}>")


def ids_in(text):
    found = set(ID.findall(text))
    for a, b in RANGE.findall(text):
        found |= {f"E{n:0{len(a)}d}" for n in range(int(a), int(b) + 1)}
    return found


def cells(line):
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def tables(lines):
    """Yield (header, [(line number, cells)]) for each markdown table outside code fences."""
    block, fenced = [], False
    for n, line in enumerate(lines + [""], 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if not fenced and line.lstrip().startswith("|"):
            block.append((n, cells(line)))
            continue
        if len(block) >= 2 and all(re.fullmatch(r":?-+:?", c) for c in block[1][1]):
            yield block[0][1], block[2:]
        block = []


def check(text, evidence_dir=None):
    errors, warnings, ledger, ledger_lines = [], [], {}, set()
    lines = text.splitlines()
    all_tables = list(tables(lines))

    for header, rows in all_tables:
        if header[0].upper() != "ID":
            continue
        for n, row in rows:
            ledger_lines.add(n)
            row = row + [""] * (len(header) - len(row))
            eid = row[0].strip("*` ")
            if not ID.fullmatch(eid):
                errors.append(f"line {n}: ledger ID '{eid}' is not in the form E01")
                continue
            if eid in ledger:
                errors.append(f"line {n}: {eid} is in the ledger twice")
            ledger[eid] = n
            found = [c for c in CLASSES if c in (row[2] if len(row) > 2 else "")]
            if not found:
                errors.append(f"line {n}: {eid} has no class ({' / '.join(CLASSES)})")
            if found and found != ["UNKNOWN"]:
                if len(row) < 4 or not row[3]:
                    errors.append(f"line {n}: {eid} has no evidence")
                if len(row) > 5 and not row[5]:
                    warnings.append(f"line {n}: {eid} has no search boundary")

    if not ledger:
        errors.append("no findings ledger found (a table whose first column is 'ID')")

    for header, rows in all_tables:
        for n, row in rows:
            if n in ledger_lines:
                continue
            joined = " | ".join(row)
            if any(c in joined for c in CLASSES[:3]) and not ids_in(joined):
                errors.append(f"line {n}: classed claim without an evidence ID: {joined[:80]}")
            if re.search(r"\bH1\b", joined) and not re.search(r"\bH2\b", joined):
                errors.append(f"line {n}: hypothesis H1 has no rival H2")

    cited, fenced = set(), False
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        if fenced:
            continue
        if n not in ledger_lines:
            used = ids_in(line)
            cited |= used
            for eid in sorted(used - set(ledger)):
                errors.append(f"line {n}: {eid} is cited but not in the ledger")
        left = PLACEHOLDER.search(re.sub(r"`[^`]*`", "", line))
        if left:
            warnings.append(f"line {n}: template placeholder left? {left.group(0)[:60]}")

    for eid in sorted(set(ledger) - cited):
        warnings.append(f"line {ledger[eid]}: {eid} is in the ledger but never cited")

    if evidence_dir is not None:
        names = [p.name for p in pathlib.Path(evidence_dir).iterdir()]
        for eid in sorted(ledger):
            if not any(re.match(rf"{eid}(?!\d)", name) for name in names):
                warnings.append(f"{eid}: no file starting with {eid} in the evidence folder")
    return errors, warnings


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("report")
    p.add_argument("--evidence", help="evidence folder: warns when an ID has no saved file")
    args = p.parse_args()
    try:
        errors, warnings = check(pathlib.Path(args.report).read_text(encoding="utf-8"), args.evidence)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Cannot check: {e}", file=sys.stderr)
        return 2
    for e in errors:
        print(f"ERROR {e}")
    for w in warnings:
        print(f"WARN  {w}")
    print(f"{len(errors)} errors, {len(warnings)} warnings. Form only: this does not prove the claims are true.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
