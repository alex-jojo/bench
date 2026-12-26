---
name: state-prediction-p12-h09
description: |
  Skill for Instance P12 with shared toggle operation
---

# Glyph-Specific Toggle Rules for Instance P12

## Purpose
Apply glyph-specific toggle rules for Instance P12 using a shared cell-toggle operation

## When to Use
When executing transitions for Instance P12 based on glyph type and cell value

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Knowledge of the cell's current value (0 or 1)

## Workflow
### Glyph g1 Transition Rule
1. If the clicked cell is **0**:
   - [reuse skill: cell-toggle | when: cell is 0 | provides: toggle cell value]
2. If the clicked cell is **1**:
   - [reuse skill: cell-toggle | when: cell is 1 | provides: toggle cell value]
   - Toggle the cell to the right (col+1) if within bounds
   - Toggle the cell below (row+1) if within bounds

### Glyph g2 Transition Rule
1. If the clicked cell is **0**:
   - [reuse skill: cell-toggle | when: cell is 0 | provides: toggle cell value]
   - Toggle the cell above (row-1) if within bounds
   - Toggle the cell to the upper right (row-1, col+1) if within bounds

### Glyph g3 Transition Rule
1. Always:
   - [reuse skill: cell-toggle | when: any value | provides: toggle cell value]

## Verification
Confirm that:
- The clicked cell's value has been inverted (0→1 or 1→0)
- Additional cells (as per glyph rules) have been toggled appropriately
- No unintended cells were modified
- Boundary conditions were respected

## Constraints / Guardrails
- Only apply rules for the specific glyph type
- Respect board boundaries for neighbor toggles
- Use original board state for simultaneous updates
- Do not assume behavior for unobserved cases

## Output
Board state updated according to glyph-specific toggle rules with shared cell-toggle operation
