---
name: state-prediction-p03-h16
description: |
  Applies glyph-specific value toggling rules using a reusable toggle operation
---

# Skill for P03: Glyph Transition Rules with Value Toggling

## Purpose
Applies glyph-specific value toggling rules to cells based on their glyph type (g1/g2/g3) using a reusable toggle operation.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- When the task requires applying glyph-specific value toggle logic

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell's glyph** (g1/g2/g3) and its current value (0 or 1)
2. **Apply glyph-specific logic**:
   - **For g2**: [reuse skill: toggle-cell-value | when: cell value is 0 | provides: self-toggle]  
     (No action for g2 cells with value 1 - no evidence observed)
   - **For g3**: [reuse skill: toggle-cell-value | when: any value | provides: self-toggle]  
     (Always toggle g3 cells regardless of value)
   - **For g1**: [reuse skill: toggle-cell-value | when: unknown | provides: pending verification]  
     (No clicks performed on g1 cells in this trajectory)
3. **Apply all changes simultaneously** using the original board state
4. **Verify the toggle** occurs only for the clicked cell (no neighbor effects observed)

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1) as per glyph rules
- Ensure no other cells have been modified
- Validate no neighbor effects were triggered (consistent with toggle-cell-value constraints)

## Constraints / Guardrails
- **Glyph specificity**: Rules are applied based on the cell's glyph type
- **Value dependency**: g2 rules depend on the cell's value before the click
- **Boundary handling**: Only valid 3x3 grid positions are considered
- **State preservation**: All changes use the board state before the click

## Output
- The clicked cell's value is toggled (0 ↔ 1) according to its glyph type
- All other cells remain unchanged
- No neighbor cells are modified
