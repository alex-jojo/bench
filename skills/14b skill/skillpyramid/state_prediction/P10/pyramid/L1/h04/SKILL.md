---
name: state-prediction-p10-h04
description: |
  Transition Rules for Glyphs in Instance P10
---

# Transition Rules for Glyphs in Instance P10

## Glyph g1
**Rule**: When a g1 cell is **0**, clicking it [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle cell's value] and toggles the cell to the right (if in bounds).  
**Evidence**:  
- **Step 3 (click D)**: Initial state `000000011` → D=0, E=0. After clicking, D=1, E=1.  
- **Step 4 (click B)**: Initial state `000100101` → B=0, C=0. After clicking, B=1, C=1.  
**Unresolved**: No observations for g1 cells with value **1**. The rule for clicking a **1** is unknown.

---

## Glyph g2
**Rule**: When a g2 cell is **0**, clicking it [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle cell's value] and toggles the cell to the right (if in bounds).  
**Evidence**:  
- **Step 2 (click G)**: Initial state `100000011` → G=0, H=1. After clicking, G=1, H=0.  
**Unresolved**: No observations for g2 cells with value **1**. The rule for clicking a **1** is unknown.

---

## Glyph g3
**Rule**: Clicking a g3 cell always [reuse skill: toggle-cell-value | when: any value | provides: toggle cell's value], regardless of its current value (**0** or **1**).  
**Evidence**:  
- **Step 1 (click A)**: Initial state `100000011` → A=1. After clicking, A=0.  
- **Step 5 (click C)**: Initial state `010100101` → C=0. After clicking, C=1.  
**Unresolved**: None. Both **0** and **1** cases are observed and follow the same rule.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule** for the glyph:  
   - **g1 or g2**: If the cell is **0**, [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle cell's value] and toggle the cell to the right (if in bounds).  
   - **g3**: [reuse skill: toggle-cell-value | when: any value | provides: toggle cell's value] regardless of its state.  
4. **Update the board** simultaneously using the original state before the click.  

**Note**: Rules for g1 and g2 when the cell is **1** are not observed and require further testing.
