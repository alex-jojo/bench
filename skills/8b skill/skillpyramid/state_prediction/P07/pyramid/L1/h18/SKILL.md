---
name: state-prediction-p07-h18
description: |
  Applies cell state inversion using foundational toggle operation
---

# Skill: Cell State Inversion

## Purpose
Applies state inversion to a clicked cell using a foundational toggle operation.

## When to Use
- When applying basic cell state transitions
- As part of board state modification workflows

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click

## Workflow
1. Identify the clicked cell (A-I)
2. [reuse skill: toggle-cell-state | when: clicking any cell | provides: state inversion]
3. Apply changes simultaneously using the original board state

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
