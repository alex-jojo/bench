---
name: cell-value-flip
description: |
  Atomic operation to toggle the clicked cell's value (0↔1) regardless of glyph or pre-click state
---

# Cell Value Flip Operation

## Purpose
Provide a reusable atomic capability to flip the clicked cell's value (0 to 1 or 1 to 0) as the universal base operation across all glyphs.

## When to Use
Whenever any cell (regardless of glyph) is clicked, as the foundational action before applying glyph-specific neighbor rules.

## Inputs / Expected Context
- The current value of the clicked cell (0 or 1)
- No prior context about neighbors or glyphs required for this operation

## Workflow
1. Identify the clicked cell's current value (0 or 1)
2. [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]
3. Toggle the value: 0 → 1 or 1 → 0
4. Apply the change simultaneously with other operations using the original board state

## Verification
Confirm that the clicked cell's value has been successfully toggled (0→1 or 1→0) without unintended changes to other cells.

## Constraints / Guardrails
- Only affects the clicked cell itself
- Does not trigger chained reactions or neighbor updates
- Applied using the original board state before any clicks
- Independent of glyph type, neighbor rules, or task goals

## Output
The updated value of the clicked cell (toggled state)
