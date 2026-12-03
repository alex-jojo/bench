---
name: dependency-cu01-cu01-r03
description: |
  Use the verified Runtime → Glyph → Font route to complete a Font-only installation order.
---

# Install and Submit Font

## Purpose
Deliver `font_ready` on a Font-only work order using the verified route from empty stock.

## When to Use
Use this route when Font is the only requested output. The full route was verified from empty stock; if outputs are supplied or already completed, reuse them and check that the current state supports each remaining step.

## Inputs / Expected Context
The requested output, `starting_stock`, any successful installation receipts, and the remaining work-unit and call budgets.

## Workflow
1. From empty stock, follow the verified installation order: `install_runtime` → `install_glyph` → `install_font`. The full route uses three work units and four calls including submission, with no inspection.
2. Before each proposed installation, apply the readiness check and use its result to decide whether to skip, proceed, or withhold the step.  
   [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: a safe step decision and a ready set updated only on confirmed success]
3. Run `submit_installation` once `font_ready` is confirmed.

## Verification
In the verified run, Runtime installed from empty stock, Glyph installed with only Runtime ready, and Font installed with Runtime and Glyph ready. Each successful receipt confirmed the named output. Submission accepted the image with Runtime, Glyph, and Font ready. Skip inspection when readiness is already known.

## Constraints / Guardrails
Install only missing outputs needed for the order, check both budgets, and reorder steps only when their independence is established. The trace shows that Glyph did not need Font and that no components beyond Runtime, Glyph, and Font were needed for this delivery. It does not establish whether Glyph can install without Runtime or whether Font can install with either or both earlier outputs absent. Runtime could be required directly by Font, required indirectly through Glyph, or unnecessary for Font. A shorter route or different order was not ruled out.

## Output
A submitted work image with `font_ready` confirmed.
