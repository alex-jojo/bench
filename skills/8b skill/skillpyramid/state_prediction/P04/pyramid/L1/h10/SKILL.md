---
name: state-prediction-p04-h10
description: |
  Skill for Transition Rules of Glyphs g1, g2, and g3 with flipped cell operation
---

# Skill for Transition Rules of Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific toggle rules using a shared flip operation for clicked cells.

## When to Use
When handling transition rules for glyphs g1, g2, and g3 in the P04 task.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 board

## Workflow
1. [reuse skill: flip-cell-value | when: any glyph click | provides: flip clicked cell]
2. For g1: Toggle the cell **two steps right and one step down** (if within bounds)
3. For g2: No additional toggles (only the clicked cell is flipped)
4. For g3: Toggle the **left neighbor** and the cell **two steps down** (if within bounds)

## Verification
Confirm:
- Clicked cell value is flipped (0→1 or 1→0)
- Neighbor toggles match glyph-specific rules
- Boundary conditions are clipped without chained effects

## Constraints / Guardrails
- Only affects the clicked cell and explicitly specified neighbors
- Applies simultaneously using original board state
- No interactions with unlisted neighbors or cells outside bounds

## Output
Updated board state with glyph-specific toggles applied
