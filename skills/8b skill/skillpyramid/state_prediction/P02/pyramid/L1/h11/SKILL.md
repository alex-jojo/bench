---
name: state-prediction-p02-h11
description: |
  Apply glyph-specific rules using the toggle-cell skill for core cell flipping
---

# Glyph Transition Rules with Toggle Operation

## Purpose
Apply glyph-specific transition rules using the toggle-cell skill to flip cell values and neighbors based on glyph type and original state.

## When to Use
When a cell with glyph g1, g2, or g3 is clicked and requires state transitions according to its glyph's rules.

## Inputs / Expected Context
- Clicked cell's glyph (g1, g2, or g3)
- Clicked cell's original value (0 or 1)
- Board state before any changes

## Workflow
1. **Identify the glyph** of the clicked cell (e.g., A is g1, B is g3, etc.).
2. **Check the original value** of the clicked cell before the click.
3. **Apply the rule**:
   - For **g1**: [reuse skill: toggle-cell | when: clicking g1 | provides: toggle]. If it was 1, flip the cell directly below it (if it exists).
   - For **g2**: [reuse skill: toggle-cell | when: clicking g2 | provides: toggle].
   - For **g3**: [reuse skill: toggle-cell | when: clicking g3 | provides: toggle]. If it was 1, flip the cell directly to the right (if it exists).
4. **Handle boundaries**: If the affected neighbor is out of bounds, skip it (no change).

## Verification
- Confirm the clicked cell's value has changed
- Verify neighbor flips occur only when specified by glyph rules
- Ensure no unintended modifications to other cells

## Constraints / Guardrails
- Only applies to cells with g1, g2, or g3 glyphs
- Neighbor flips are conditional on original cell value
- Preserves toggle-cell's atomic operation without additional side effects

## Output
The clicked cell and its specified neighbors have values updated according to glyph-specific rules, with all changes applied simultaneously using the original board state.
