---
name: 0stack-pcb-design-review
description: Apply a PCB design checklist to hardware proposals, datasheets, schematics, layouts and BOMs. Use when asked to identify common board design problems or assess readiness for prototyping or production.
---

# PCB design review

Identify the revision, intended user, build quantity and decision under review. Use the available evidence and flag missing inputs only where they affect that decision. Separate feedback specific to this board from general design preferences.

## Review the design

- **Product fit.** Compare the proposed workflow with an existing board or off-the-shelf alternative. State what the new hardware enables and whether a smaller change could deliver it.
- **User connections.** Walk through setup, recovery and replacement. For finished products, flag user soldering, crimping or unusual cables. Prefer common plug-in standards. For lab fixtures, check that any special harness is available, preassembled and documented. Verify pitch, contact side, pin order at both ends, polarity and mating life. A symmetric power pinout can hide reversed signals.
- **Size and layers.** Check enclosure fit, mounting clearance, connector access and cable bends before suggesting a smaller outline. Compare four and six layers when relevant using equivalent quantities, finish, via rules and assembly assumptions. Preserve routing feasibility, return paths, impedance and thermal margins. Explain what drives the choice.
- **Startup and reset.** Trace every supply through attach, negotiation, normal load, disconnect and restart. Include alternate sources and backfeed through signal pins. Estimate charging current from capacitance times voltage change divided by rise time, then add concurrent load. Compare with source, switch and connector limits. Check discharge thresholds and fault behavior. Request startup and reset waveforms when timing is uncertain.
- **Sustained operation.** Compare advertised performance with firmware limits, power budget and measured temperatures under simultaneous loads. A protection trip threshold alone cannot establish continuous current. Identify which claims still need bench tests and how to test them.
- **Manufacturing and cost.** Verify lead-free finish, components, paste and rework solder. Reject leaded HASL. If pricing assumes a leaded finish, mark the lead-free cost unknown and check the actual fabrication selection separately. For tscircuit builds, verify every populated part’s pinned JLCPCB/LCSC C-number against its package and function. Multiply quantity per board by batch size and compare with dated stock. Separate prototype availability from production availability. Rank major costs and identify omissions such as cables, programming, test, shipping and duty.

## Report the decision

Lead with what can proceed at the requested stage. For each material concern, cite a page, reference designator, file or measurement, explain the consequence and give the smallest check or change that would resolve it. Distinguish confirmed defects, unverified claims and optional improvements. State what passed when evidence supports it.

For example, if a prototype needs 20 switches and production needs 400, stock of 150 covers the prototype but leaves production short by 250. State the date and whether stock is reserved.

A review grants no ordering authority. Before preparing, quoting or placing a JLCPCB order, use the separate 0stack-order-pcb-jlc skill and complete its checks.
