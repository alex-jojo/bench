---
name: toggle-cell-state
description: |
  Toggles the clicked cell's state (0 ↔ 1) without affecting neighbors
---

# Toggle Cell State

## Purpose
Flips the state of a clicked cell between 0 and 1 without modifying neighboring cells.

## When to Use
- Any cell click operation requiring basic state inversion
- As a foundational operation for glyph-specific rules

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click

## Workflow
1. Identify the clicked cell (A-I)
2. Check its current state (0 or 1)
3. Flip the state (0 → 1 or 1 → 0)
4. Apply the change simultaneously with other cells using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure no neighboring cells were modified

## Constraints / Guardrails
- Only affects the clicked cell
- Does not handle neighbor interactions
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state

## Output
- Updated cell state (0 ↔ 1) for the clicked cell

[reuse skill: toggle-cell-state | when: cell_click | provides: state_inversion]
