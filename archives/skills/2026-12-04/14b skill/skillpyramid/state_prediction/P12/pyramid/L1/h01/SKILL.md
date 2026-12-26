---
name: state-prediction-p12-h01
description: |
  Provisional Skill for Instance P12 with shared toggle operation
---

# Provisional Skill for Instance P12

## Purpose
Predict state transitions for Instance P12 by applying glyph-specific rules built on the shared cell-toggle operation

## When to Use
When executing state transitions for Instance P12 based on observed glyph behaviors and board boundaries

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Knowledge of board boundaries (3x3 grid)

## Workflow
1. Identify the clicked cell's glyph type (g1, g2, or g3) and current value (0 or 1)
2. [reuse skill: cell-toggle | when: cell click | provides: base value inversion]
3. Apply glyph-specific neighbor modification rules:
   - **For g1**:
     - Always flip the right neighbor (if column < 3)
     - If in row 1, also flip the cell below-right (row 2, column +1)
   - **For g2 and g3**:
     - No additional neighbor modifications
4. Clip changes at board boundaries (no wrap-around)
5. Apply all changes simultaneously using the original board state

## Verification
Confirm that the cell's value has been inverted (0 became 1 or 1 became 0) via the [cell-toggle] reuse reference, and that any additional neighbor modifications follow the glyph-specific rules.

## Constraints / Guardrails
- Only the clicked cell is modified via [cell-toggle]
- Neighbor modifications (if any) are handled separately per glyph rules
- Boundary conditions are respected (no wrap-around)
- Changes are applied simultaneously using original state
- Rules apply independently of the goal and remaining clicks

## Output
Board state with updated cell values based on glyph-specific rules and the shared cell-toggle operation
