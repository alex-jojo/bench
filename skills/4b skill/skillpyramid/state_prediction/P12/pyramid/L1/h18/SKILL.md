---
name: state-prediction-p12-h18
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3, leveraging reusable cell-flip base operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Implement glyph-specific state transitions using a reusable cell-flip base operation, with variations in neighbor effects handled by glyph-specific rules.

## When to Use
- When applying state transitions for glyphs g1, g2, or g3.
- As a foundation for glyph-specific neighbor rule implementations.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Neighbor positions and original states

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: cell clicked | provides: flipped cell value (0 ↔ 1)]
3. Apply glyph-specific neighbor rules independently based on original states.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify neighbor states match glyph-specific rules applied to original values.

## Constraints / Guardrails
- The base operation (cell-flip-base) does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states updated according to glyph-specific rules.
