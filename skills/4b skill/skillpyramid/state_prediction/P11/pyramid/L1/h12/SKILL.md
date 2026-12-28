---
name: state-prediction-p11-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define atomic rules for glyph-based cell transitions, delegating base flip operations to a reusable skill.

## When to Use
When applying glyph-specific state transitions for a 3x3 board with glyphs g1, g2, and g3.

## Inputs / Expected Context
- A cell with glyph g1, g2, or g3.
- The cell's current value (0 or 1).
- Board boundaries for neighbor validation.

## Workflow
1. [reuse skill: base-cell-flip | when: clicking g1 or g3 | provides: flip the clicked cell]
2. [reuse skill: base-cell-flip | when: clicking g2 and cell value is 1 | provides: flip right neighbor]
3. For g2:
   - If the clicked cell is g2 and its original value is 1, the right neighbor flips (1 → 0).
   - If the clicked cell is g2 and its original value is 0, no change is observed.

## Verification
Confirm:
- Clicking g1 or g3 toggles the cell (0 ↔ 1) without neighbor changes.
- Clicking g2 (as 1) flips the right neighbor (1 → 0).
- No unintended side effects in boundary or edge cases.

## Constraints / Guardrails
- Base-cell-flip handles all universal flip operations for g1/g3.
- g2 rules remain distinct and apply only when the cell is 1.
- Neighbors are only affected by g2 when explicitly defined.
- Boundary cells (edges of the board) are treated as having no neighbors.

## Output
- g1/g3: Clicked cell flipped (0 ↔ 1) with no neighbor changes.
- g2: Right neighbor flipped (1 → 0) when clicked as 1.
