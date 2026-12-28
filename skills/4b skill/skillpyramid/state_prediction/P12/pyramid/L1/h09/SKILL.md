---
name: state-prediction-p12-h09
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3, leveraging a reusable cell-flip base operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific state transitions by delegating the core cell-flip operation to a reusable base skill, with glyph-specific neighbor rules as refinements.

## When to Use
- When a cell is clicked and needs state transitions based on its glyph.
- As a composite skill combining a reusable base flip operation with glyph-specific neighbor logic.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Glyph-specific neighbor rules (e.g., g1 affects right/down, g2 affects down/right, g3 affects none)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: clicked cell | provides: flipped clicked cell]
3. Apply glyph-specific neighbor rules:
   - For **g1**: Flip the clicked cell, and toggle neighbors based on their original value (0 → 1 for neighbors with 1, 1 → 0 for neighbors with 0).
   - For **g2**: Flip the clicked cell, and adjust down and right neighbors (0 → 1 for down, 0 → 0 for right).
   - For **g3**: Flip the clicked cell only.
4. Simultaneously update all affected cells using the original board state.
5. Clip at boundaries and ignore cells outside the grid.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify neighbor states match glyph-specific rules applied to their original values.
- Ensure no unintended state changes to non-clicked cells.

## Constraints / Guardrails
- The base flip operation (cell-flip-base) does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects down/right, g3 affects none).
- Boundary conditions (out-of-bounds neighbors) are ignored.
- This skill delegates the core flip operation to cell-flip-base and applies glyph-specific refinements.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states updated according to glyph-specific rules.
- All changes applied simultaneously using the original board state.
