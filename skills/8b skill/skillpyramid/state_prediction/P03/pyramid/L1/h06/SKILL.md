---
name: state-prediction-p03-h06
description: |
  Applies transition rules for glyphs g1, g2, and g3 by reusing the toggle-cell skill for core operations
---

## Purpose
Applies transition rules for glyphs g1, g2, and g3 by reusing the toggle-cell skill for core operations.

## When to Use
When a cell is clicked and requires toggling based on its glyph, with specific neighbor interactions for g2.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board
- The glyph of the clicked cell (g1, g2, or g3)

## Workflow
1. **For g1 or g3:**
   - [reuse skill: toggle-cell | when: clicked cell is g1/g3 | provides: toggle]
2. **For g2:**
   - Check the original value of the clicked cell.
   - Apply [reuse skill: toggle-cell | when: clicked cell is g2 | provides: toggle].
   - If the original value was 1:
     - Apply [reuse skill: toggle-cell | when: left neighbor exists | provides: toggle] to the left neighbor.
     - Apply [reuse skill: toggle-cell | when: up neighbor exists | provides: toggle] to the up neighbor.

## Verification
Confirm the clicked cell's value is toggled, and left/up neighbors (if applicable) are toggled based on the original value.

## Constraints / Guardrails
- Only affects the clicked cell and its left/up neighbors when applicable.
- Neighbors outside the board are ignored.
- Applies simultaneously with other cell updates using the original board state.

## Output
The clicked cell's value is toggled, and left/up neighbors (if applicable) are toggled based on the original value.
