---
name: state-prediction-p12-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3, reusing cell-flip-base for core flipping operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Defines state transitions for glyphs g1, g2, and g3, leveraging a reusable base operation for cell flipping.

## When to Use
- When applying state transitions for glyphs g1, g2, or g3.
- As a foundational component for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Glyph-specific neighbor rules (if applicable)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: cell clicked | provides: flipped clicked cell's state]
3. Apply glyph-specific neighbor rules independently (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.
- Check that glyph-specific neighbor rules are applied as defined.

## Constraints / Guardrails
- The base flip operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.
- This skill does not redefine neighbor rules; it delegates to glyph-specific implementations.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
- Glyph-specific neighbor effects applied as per their definitions.
