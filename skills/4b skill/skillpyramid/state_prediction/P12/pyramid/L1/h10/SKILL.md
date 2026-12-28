---
name: state-prediction-p12-h10
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3, using reusable cell-flip base operation
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Define glyph-specific state transitions using a reusable cell-flip base operation, with variations in neighbor effects.

## When to Use
- When applying state transitions for glyphs g1, g2, or g3.
- As a refinement of the universal cell-flip base operation.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Neighbor cells' original states (for glyph-specific rules)

## Workflow
1. For glyph g1:
   - [reuse skill: cell-flip-base | when: clicked on g1 | provides: flip cell]
   - If the cell is 1: No neighbors affected.
   - If the cell is 0: No neighbors affected.

2. For glyph g2:
   - [reuse skill: cell-flip-base | when: clicked on g2 | provides: flip cell]
   - If the cell is 1: Apply neighbor_table_10 and 11 rules (neighbors flip to 0).
   - If the cell is 0: No neighbors affected.

3. For glyph g3:
   - [reuse skill: cell-flip-base | when: clicked on g3 | provides: flip cell]
   - If the cell is 0: No neighbors affected.
   - If the cell is 1: No rule observed (insufficient evidence).

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify neighbor states match glyph-specific rules.

## Constraints / Guardrails
- Cell-flip-base handles universal cell toggling; glyph-specific rules manage neighbor effects.
- Boundary conditions (out-of-bounds neighbors) are ignored.
- Insufficient evidence for g3 when clicked on 1.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states updated according to glyph-specific rules.
