---
name: state-prediction-p07-h19
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 using toggle-cell-state
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific state transitions using a reusable toggle operation for cells.

## When to Use
- When handling clicks on cells with glyphs g1, g2, or g3
- As part of state prediction tasks requiring glyph-based rules

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3)
2. [reuse skill: toggle-cell-state | when: cell click | provides: state inversion]

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure no neighboring cells were modified
- Validate glyph-specific behavior remains consistent

## Constraints / Guardrails
- Only affects the clicked cell
- Does not handle neighbor interactions (handled by toggle-cell-state)
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state
- Glyph-specific behavior must be defined in task context

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Maintains glyph-specific behavior patterns
