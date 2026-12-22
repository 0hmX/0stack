#!/usr/bin/env python3
"""Compare a tscircuit design with its BOM and placement (CPL) files.

Export the circuit JSON with --disable-parts-engine so it holds only the
C-numbers pinned in the source. Exits 1 on any problem, 2 on unusable input.
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict

REF_COLUMNS = ("designator", "reference", "ref")
PART_COLUMNS = ("jlcpcb part #", "jlcpcb part", "lcsc part #", "lcsc part", "lcsc", "c-number")


def load_design(path):
    with open(path, encoding="utf-8") as file:
        elements = json.load(file)
    sources = {e["source_component_id"]: e for e in elements if e["type"] == "source_component"}
    design, test_points = [], []
    for element in elements:
        if element["type"] != "pcb_component":
            continue
        source = sources.get(element.get("source_component_id"))
        if source is None:
            continue
        pinned = (source.get("supplier_part_numbers") or {}).get("jlcpcb") or []
        if source.get("ftype") == "simple_test_point" and not pinned:
            test_points.append(source["name"])
            continue
        design.append((source["name"], set(pinned), bool(element.get("do_not_place"))))
    return design, test_points


def load_rows(path, needs_part):
    """Return (designator, C-number) pairs, splitting grouped rows like "R1,R2"."""
    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        headers = {(name or "").strip().lower(): name for name in reader.fieldnames or []}
        ref_column = next((headers[c] for c in REF_COLUMNS if c in headers), None)
        part_column = next((headers[c] for c in PART_COLUMNS if c in headers), None)
        if ref_column is None or (needs_part and part_column is None):
            raise ValueError(f"{path}: missing designator or C-number column in {list(headers.values())}")
        return [
            (ref, (row.get(part_column) or "").strip() if part_column else "")
            for row in reader
            for ref in re.split(r"[,;\s]+", (row[ref_column] or "").strip())
            if ref
        ]


def reconcile(design, bom_rows, cpl_rows):
    problems = []
    bom = dict(bom_rows)
    cpl_refs = {ref for ref, _ in cpl_rows}
    placed = {ref: pinned for ref, pinned, skipped in design if not skipped}
    skipped = {ref for ref, _, is_skipped in design if is_skipped}

    names_by_file = {
        "design": [ref for ref, _, _ in design],
        "BOM": [ref for ref, _ in bom_rows],
        "placement file": [ref for ref, _ in cpl_rows],
    }
    for label, names in names_by_file.items():
        problems += [f"{ref}: appears {n} times in the {label}" for ref, n in Counter(names).items() if n > 1]

    for ref, pinned in placed.items():
        part = bom.get(ref, "")
        if ref not in bom:
            problems.append(f"{ref}: missing from BOM")
        elif not part:
            problems.append(f"{ref}: no C-number in BOM")
        elif not re.fullmatch(r"C\d+", part):
            problems.append(f"{ref}: invalid C-number {part!r} in BOM")
        elif pinned and part not in pinned:
            problems.append(f"{ref}: BOM has {part}, design pins {', '.join(sorted(pinned))}")
        if not pinned:
            hint = f" (BOM has unverified {part})" if part else ""
            problems.append(f"{ref}: no C-number pinned in the design{hint}")
        if ref not in cpl_refs:
            problems.append(f"{ref}: missing from placement file")

    for ref in sorted((set(bom) | cpl_refs) - set(placed)):
        reason = "marked doNotPlace" if ref in skipped else "not in the design"
        problems.append(f"{ref}: in the order files but {reason}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--circuit", required=True)
    parser.add_argument("--bom", required=True)
    parser.add_argument("--cpl", required=True)
    parser.add_argument("--boards", type=int, required=True)
    args = parser.parse_args()
    if args.boards < 1:
        parser.error("--boards must be at least 1")

    try:
        design, test_points = load_design(args.circuit)
        bom_rows = load_rows(args.bom, needs_part=True)
        cpl_rows = load_rows(args.cpl, needs_part=False)
        if not design:
            raise ValueError(f"{args.circuit}: no placed components found")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Cannot reconcile: {error}", file=sys.stderr)
        return 2

    problems = reconcile(design, bom_rows, cpl_rows)
    skipped = sorted(ref for ref, _, is_skipped in design if is_skipped)
    refs_by_part = defaultdict(list)
    for ref, part in bom_rows:
        if part:
            refs_by_part[part].append(ref)

    print(f"{len(design) - len(skipped)} parts to place on each of {args.boards} boards")
    for part, refs in sorted(refs_by_part.items()):
        print(f"  {part}: {len(refs) * args.boards} needed ({', '.join(refs)})")
    if skipped:
        print(f"doNotPlace, confirm each is intentional: {', '.join(skipped)}")
    if test_points:
        print(f"Test points with no part, confirm each is bare copper: {', '.join(test_points)}")
    if problems:
        print(f"NOT READY: {len(problems)} problems")
        for problem in problems:
            print(f"  {problem}")
        return 1
    print("Files match the design. Stock, part choice and lead-free status still need checking.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
