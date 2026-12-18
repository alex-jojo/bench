---
name: state-prediction-p06-h12
description: |
  Skill for P06: Button Transition Rules with Reused Flipping Logic
---

# Skill for P06: Button Transition Rules

## Purpose
Apply glyph-value-dependent cell flipping and neighbor interactions using a reusable core operation.

## When to Use
- When predicting state transitions for P06 tasks.
- When the clicked cell's glyph (g1, g2, g3) and value (0/1) are known.
- When neighbor interactions depend on glyph type and cell value.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Trigger Reuse**: [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph and value known | provides: flip and neighbor interaction based on glyph and value] to handle flipping and neighbor interactions.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate that neighbors are flipped according to glyph and value rules.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Assumes neighbor interactions are defined by the shared skill's rules.
- Requires the original board state for simultaneous updates.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules.
