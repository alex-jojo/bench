---
name: state-prediction-p05-g2-toggle
description: |
  Atomic skill to toggle g2 cell state regardless of its current value
---

# g2 Cell Toggle Skill

## Purpose
Toggle the state (0 ↔ 1) of a g2 cell when clicked, without affecting other cells.

## When to Use
- When a g2 cell (A, C, G) is clicked in any state (0 or 1).

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).
- Confirmation that the cell is a g2 glyph.

## Workflow
[reuse skill: state-prediction-p05-g2-toggle | when: g2 cell clicked | provides: toggle g2 cell state]
- Flip the clicked g2 cell's value (0 → 1 or 1 → 0).
- No changes to neighboring cells or other glyphs.

## Verification
- Confirm the clicked g2 cell's state flips to the opposite value.
- Ensure no unintended modifications to other cells or glyphs.

## Constraints / Guardrails
- Only applicable to g2 cells (A, C, G).
- Does not affect neighboring cells or other glyphs (g1, g3).
- Assumes no chained interactions or delayed effects.
- Must be used with original board state for simultaneous updates.

## Output
- The clicked g2 cell's value is flipped (0 ↔ 1).
