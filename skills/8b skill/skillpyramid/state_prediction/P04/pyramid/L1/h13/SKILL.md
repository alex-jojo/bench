---
name: state-prediction-p04-h13
description: |
  Skill for P04: Button Transition Rules with Flipping Reuse
---

# Skill for P04: Button Transition Rules

## Purpose
Apply glyph-specific transition rules for P04, delegating cell flipping to a reusable skill.

## When to Use
When handling button clicks in the P04 task with glyph-specific neighbor interactions.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 board
- Glyph type (g1, g2, or g3)

## Workflow
1. **For g1 (D, G, I)**:
   - [reuse skill: flip-cell-value | when: clicking g1 | provides: flip cell]
   - Leave all neighbors unchanged

2. **For g2 (B, F, H)**:
   - [reuse skill: flip-cell-value | when: clicking g2 | provides: flip cell]
   - Leave all neighbors unchanged

3. **For g3 (A, C, E)**:
   - [reuse skill: flip-cell-value | when: clicking g3 | provides: flip cell]
   - If the clicked cell has a left neighbor, flip it as well (column > 1)
   - If at leftmost column (A, C), only flip the clicked cell

## Verification
Confirm:
- Clicked cell value is toggled via flip-cell-value
- Left neighbor (if exists) is flipped for g3
- No other cells are affected

## Constraints / Guardrails
- Only affects the clicked cell and its left neighbor (for g3)
- Preserves boundary conditions for leftmost columns
- Glyph-specific neighbor rules remain task-specific

## Output
- Clicked cell value toggled (0→1 or 1→0)
- Left neighbor (if exists) toggled for g3
- All other cells remain unchanged
