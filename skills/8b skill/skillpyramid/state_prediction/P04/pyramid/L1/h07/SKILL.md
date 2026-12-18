---
name: state-prediction-p04-h07
description: |
  Skill for P04: Transition Rules for Glyphs g1, g2, and g3 with flipped cell base operation
---

# Skill for P04: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Handle transition rules for glyphs g1, g2, and g3 by combining a reusable cell flip operation with glyph-specific neighbor interactions.

## When to Use
When applying transition rules to glyphs g1, g2, or g3 on a 3x3 board. Requires knowledge of the clicked cell's glyph and position.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board (A-I)

## Workflow
1. [reuse skill: flip-cell-value | when: clicking a cell | provides: flip cell value]
2. Identify the glyph of the clicked cell (g1, g2, or g3)
3. For **g1**: No additional neighbor changes required
4. For **g2**: Flip the cell to its right (if it exists)
5. For **g3**: Flip the cell to its left (if it exists)
6. Apply changes simultaneously using the original board state

## Verification
Confirm:
- The clicked cell's value is flipped via `flip-cell-value`
- Neighbor cells are flipped according to glyph-specific rules
- No unintended side effects from combined operations

## Constraints / Guardrails
- Only affects the clicked cell and its valid neighbors
- Neighbor interactions depend on glyph type
- Applies to 3x3 boards with g1/g2/g3 glyphs
- Preserves original board state during simultaneous updates

## Output
Updated board state with:
- Clicked cell value flipped
- Relevant neighbor cells flipped based on glyph type
