---
name: cell-flip-base
description: |
  Core operation of flipping the clicked cell's state (0 ↔ 1) regardless of glyph, with variations in neighbor effects handled by glyph-specific rules.
---

# Cell-Flip Base Operation

## Purpose
Universal capability to flip the clicked cell's state (0 ↔ 1) as a base operation across all glyphs.

## When to Use
- When a cell is clicked and needs its state toggled.
- As a foundational operation for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: clicked cell is g1 or g2 | provides: flipped clicked cell]
3. Apply glyph-specific neighbor rules independently.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.

## Constraints / Guardrails
- This base operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
