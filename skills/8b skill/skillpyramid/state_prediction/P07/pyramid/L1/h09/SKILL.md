---
name: state-prediction-p07-h09
description: |
  Applies toggle-cell-state to clicked cells for glyph-agnostic state inversion
---

# Glyph-Agnostic Cell Toggle

## Purpose
Triggers the toggle-cell-state skill to invert the state of any clicked cell (0 ↔ 1) without affecting neighbors.

## When to Use
- Any cell click operation requiring basic state inversion
- As a foundational operation for glyph-specific rules

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click

## Workflow
1. [reuse skill: toggle-cell-state | when: clicking a cell | provides: toggle state]
2. Apply the toggle operation to the clicked cell using the original board state
3. Ensure no neighboring cells are modified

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
