---
name: state-prediction-p03-h07
description: |
  Applies glyph-specific toggle rules using a reusable cell toggle operation
---

# Skill for P03: Board Transition Rules with Toggle Reuse

## Purpose
Applies glyph-specific toggle rules using a reusable cell toggle operation, preserving state-based conditions while omitting neighbor effects not observed in the trajectory.

## When to Use
- When applying transition rules to the P03 3x3 board
- When the task requires glyph-specific toggle conditions

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell** and its current value (0 or 1)
2. **Check glyph type**:
   - **g1/g2/g3**: If the cell is 1, apply [reuse skill: toggle-cell-value | when: cell is 1 | provides: value toggle]
3. **Apply the change simultaneously** using the original board state

## Verification
- Confirm the clicked cell's value has flipped when conditions are met
- Ensure no other cells have been modified
- Validate that neighbor effects (observed in some rules) are omitted as per trajectory evidence

## Constraints / Guardrails
- **No neighbor effects**: This skill only toggles the clicked cell
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered, but this skill only affects the clicked cell
- **State preservation**: All changes are applied based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1) when conditions are met
- All other cells remain unchanged
- Neighbor effects are omitted as per trajectory evidence
