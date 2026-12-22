---
name: 0stack-order-pcb-jlc
description: Check and place JLCPCB PCB and assembly (PCBA) orders without missing parts, wrong C-numbers or leaded solder. Use whenever the user wants to order, reorder, quote, fabricate or assemble a board at JLCPCB/JLC/LCSC, export or upload Gerbers, BOM or pick-and-place/CPL files, choose a surface finish, check part stock, or asks "is this board ready to order?", even if they never mention assembly or lead-free.
---

# Order a PCB from JLCPCB

A bad order costs money and weeks, and JLCPCB will accept an incomplete one: unmatched, out-of-stock and unticked parts are skipped by default. Prove that every part is covered before submitting.

Preparing files, checking and quoting are fine when asked. Submitting or paying needs the user's explicit go-ahead for that order, given after they have seen the final summary below.

## 1. Pin every part in the design

Each part to be populated needs a verified C-number in the TSX: `supplierPartNumbers={{ jlcpcb: ["C25744"] }}`. Check the C-number's exact part, value, ratings and package against the design. Never guess one. This includes built-ins such as `<connector standard="usb_c" />`, which need no import but still need a verified part.

`tsci export` fills in C-numbers for unpinned parts by itself, so a full BOM does not mean anyone chose those parts. Treat an auto-filled number as a suggestion to verify and pin.

## 2. Export and reconcile

Work in an empty output folder. `<skill>` is this skill's directory.

```sh
tsci export index.circuit.tsx -f gerbers -o fab.zip && unzip -o fab.zip -d fab
tsci export index.circuit.tsx -f circuit-json --disable-parts-engine -o pinned.json
python3 <skill>/scripts/reconcile.py --circuit pinned.json --bom fab/bom.csv --cpl fab/pick_and_place.csv --boards 5
```

`--disable-parts-engine` matters: it leaves only the C-numbers pinned in the source, which is how the script spots auto-filled ones. `--boards` is the number of boards being assembled.

The script reports parts that are unpinned, missing from the BOM or placement file, or different from the design, and lists every `doNotPlace` part and unpinned test point for you to confirm. Solder jumpers are reported as missing parts; once you confirm one is only bare copper, mark it `doNotPlace`. Exit code 1 means the order is not ready. It cannot judge whether a C-number is the right part, or whether it is in stock.

Then resolve what the exporter printed:

- `cannot verify jlcpcb pick-and-place rotation`: check that part's orientation in JLCPCB's placement preview.
- `supplier_footprint_mismatch_warning` in the circuit JSON: compare the pads with the part's datasheet.
- `source_component_availability_warning`: check live stock.

For a design that isn't tscircuit, do the same comparison by hand from its schematic, BOM and placement file.

## 3. Confirm lead-free

Verify these three separately, because one does not imply the others:

| Item | Requirement |
| --- | --- |
| Board finish | Lead-free HASL or ENIG. Never "HASL (with lead)"; check the selected option, not the default. |
| Assembly solder | Lead-free paste, and lead-free wire for hand-soldered parts. A lead-free finish does not prove this. Look for it in the order options or get JLCPCB's confirmation. |
| Components | Each part is listed as lead-free or RoHS compliant. |

If any one is unverified, say so and pause. The same requirement covers later rework.

## 4. Check JLCPCB's final selection

After uploading, compare JLCPCB's own parts page with the design by designator, C-number and quantity across all boards. Look for shortfalls, substitutions, unmatched rows and unticked parts. Check the placement preview for rotation, side and pin 1.

If the page can be saved as a CSV with designator and C-number columns, rerun the script with `--bom` pointing to it. Never drop a real part or mark it do-not-place to clear a warning.

## 5. Warn about anything missing

If a required part is missing or unverified, start the reply with this and pause:

> **🚨 WARNING — INCOMPLETE ORDER — PARTS MISSING OR UNVERIFIED**
>
> | Ref | Part | C-number | Qty short | Reason | Impact |
> | --- | --- | --- | --- | --- | --- |

Continue only once it is fixed or the user has seen the table and approved those specific omissions. "It's okay to skip parts" is too general to count. Approval covers only the listed parts and does not waive the lead-free checks. Repeat the warning immediately before submission and in the final summary.

## 6. Summarize

Before submission, give the board count, finish, solder, total price, reconciliation result and everything intentionally left off. After submission, check the placed order against the design and report the order number, plus anything omitted or unconfirmed. Say that all parts were ordered only if you checked the submitted order itself.
