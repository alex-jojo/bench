---
name: state-prediction-p07-h13
description: |
  Applies glyph-specific state toggling using foundational cell toggle operation
---

# Apply Glyph-Specific State Toggling

## Purpose
Triggers state inversion for cells based on their glyph type using the foundational toggle-cell-state operation.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- As a glyph-specific wrapper for the toggle-cell-state operation

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. Identify the clicked cell (A-I) and its glyph type (g1/g2/g3)
2. Check the cell's current state (0 or 1) from the original board
3. [reuse skill: toggle-cell-state | when: cell click | provides: state inversion]
4. Apply the state change simultaneously with other cells using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure no neighboring cells were modified
- Validate the change aligns with glyph-specific behavior patterns

## Constraints / Guardrails
- Only affects the clicked cell
- Relies on toggle-cell-state for state inversion
- Does not handle neighbor interactions
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
