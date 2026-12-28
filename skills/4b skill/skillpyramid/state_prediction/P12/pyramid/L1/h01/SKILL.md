---
name: state-prediction-p12-h01
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with shared cell-flip base
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Defines state transitions for glyphs g1, g2, and g3, leveraging a shared cell-flip base operation for core flipping logic.

## When to Use
- When applying state transitions for glyphs g1, g2, and g3
- As a foundation for glyph-specific neighbor effects

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Neighbor cells' original states

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: glyph is g1/g2/g3 and state is 0/1 | provides: flip clicked cell]
3. Apply glyph-specific neighbor rules independently:
   - **g1**: Affect right and down neighbors (0 → 0 or 1 → 0)
   - **g2**: Affect right neighbor (0 → 0 or 1 → 1)
   - **g3**: Affect left and up neighbors (0 → 0 or 1 → 0)
4. Clip at boundaries and apply changes simultaneously using original board state.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1)
- Verify neighbor states match glyph-specific rules
- Ensure boundary conditions are respected

## Constraints / Guardrails
- Cell-flip-base handles core flipping logic
- Glyph-specific rules manage neighbor effects
- Boundary conditions (out-of-bounds neighbors) are ignored
- This skill does not modify neighbors directly

## Output
- Clicked cell's value flipped (0 ↔ 1)
- Neighbor states updated according to glyph-specific rules
- Changes applied simultaneously using original board state
