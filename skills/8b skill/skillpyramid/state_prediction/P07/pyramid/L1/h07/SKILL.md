---
name: state-prediction-p07-h07
description: |
  Applies glyph-specific transition rules using a reusable cell toggle operation for state prediction tasks
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable cell toggle operation for state prediction tasks.

## When to Use
- When applying transition rules for g1, g2, or g3 glyphs
- As part of state prediction workflows with defined glyph behavior

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3)
2. **Check the original value** of the clicked cell (0 or 1)
3. **Execute glyph-specific logic**:
   - For g1: [reuse skill: toggle-cell-state | when: g1 click | provides: cell toggle]
   - For g2: [reuse skill: toggle-cell-state | when: g2 click | provides: cell toggle]
   - For g3: [reuse skill: toggle-cell-state | when: g3 click | provides: cell toggle]

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Validate glyph-specific behavior remains consistent with original rules
- Ensure no neighboring cells were modified (as per toggle-cell-state constraints)

## Constraints / Guardrails
- Only affects the clicked cell (per toggle-cell-state)
- Glyph-specific rules must be implemented separately
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Maintains glyph-specific behavior patterns
