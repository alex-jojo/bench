---
name: state-prediction-p07-h12
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with state toggling
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific state transitions by reusing a foundational cell toggle operation. Handles transitions for g1, g2, and g3 glyphs while delegating state inversion to a shared atomic skill.

## When to Use
- When applying glyph-specific state rules to cells with g1, g2, or g3 glyphs
- As a specialized skill for tasks requiring glyph-based state transitions

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. Identify the clicked cell (A-I)
2. [reuse skill: toggle-cell-state | when: cell identified | provides: state inversion]
3. Apply glyph-specific rules based on the cell's glyph type (g1, g2, or g3)
4. Ensure no neighboring cells are modified; all updates are applied simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Validate that glyph-specific rules are applied correctly based on the cell's glyph type
- Ensure no neighboring cells were modified

## Constraints / Guardrails
- Only affects the clicked cell
- Glyph-specific rules must be implemented separately for g1, g2, and g3
- Applies changes based on pre-click state
- Assumes valid cell identifier (A-I) and recognized glyph type

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Glyph-specific rule application results based on the cell's glyph type
