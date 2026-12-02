---
name: state-prediction-p07-h08
description: |
  Applies glyph-specific transition rules after toggling the clicked cell's state using a reusable atomic operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules after toggling the clicked cell's state using a reusable atomic operation.

## When to Use
- When applying transition rules for glyphs g1, g2, or g3
- After using [reuse skill: toggle-cell-state | when: cell is clicked | provides: toggle state]

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3)

## Workflow
1. [reuse skill: toggle-cell-state | when: cell is clicked | provides: toggle state] Toggle the clicked cell's value (0 ↔ 1)
2. For **g1**: No neighbor changes required
3. For **g2**:
   - If value was 0: Toggle the cell to the right
   - If value was 1: Toggle the cell below
4. For **g3**:
   - If value was 0: Toggle the cell to the left
   - If value was 1: No neighbor changes required

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Validate neighbor changes match glyph-specific rules
- Ensure all changes apply simultaneously using the original board state

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors as defined by glyph rules
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state
- Does not handle neighbor interactions outside glyph-specific rules

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Optional neighbor state changes per glyph-specific rules
