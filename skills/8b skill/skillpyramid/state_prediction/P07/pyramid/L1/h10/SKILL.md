---
name: state-prediction-p07-h10
description: |
  Skill for Instance P07 with reused toggle operation
---

# Skill for Instance P07

## Purpose
Applies glyph-specific state transitions using a shared toggle operation for base cell inversion.

## When to Use
- When applying transition rules for glyphs g1, g2, and g3 in Instance P07
- As a composite skill combining base toggle with glyph-specific logic

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) for the clicked cell

## Workflow
1. Identify the clicked cell (A-I) and its glyph type (g1/g2/g3)
2. [reuse skill: toggle-cell-state | when: any cell click | provides: state inversion]
3. For g3 cells:  
   a. Check if the cell was originally 1  
   b. If yes, toggle the left neighbor (with boundary handling)
4. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Validate neighbor toggles for g3 cells when original state was 1
- Ensure no unintended modifications to other cells

## Constraints / Guardrails
- Only affects the clicked cell and its left neighbor (for g3)
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state
- Handles boundary conditions for left neighbor

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Optional left neighbor toggle for g3 cells when original state was 1
