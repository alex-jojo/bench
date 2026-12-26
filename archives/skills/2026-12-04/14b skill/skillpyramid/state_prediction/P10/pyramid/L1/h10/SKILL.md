---
name: state-prediction-p10-h10
description: |
  Skill for Instance P10: Glyph Transition Rules with Toggle Delegation
---

# Skill for Instance P10: Glyph Transition Rules with Toggle Delegation

## Glyph g1  
**Observed Rule**: Clicking a g1 cell toggles its value (0→1 or 1→0) **regardless of its previous state**.  
**Evidence**:  
- Step 3: Clicking B (g1, value 1) changed it to 0.  
- Step 4: Clicking H (g1, value 0) changed it to 1.  
**Unconfirmed Possibility**: No neighbor changes were observed in these steps, but the rules might involve neighbors if triggered by other conditions (not tested here).  

---

## Glyph g2  
**Observed Rule**: Clicking a g2 cell toggles its value (0→1 or 1→0) **regardless of its previous state**.  
**Evidence**:  
- Step 1: Clicking F (g2, value 1) changed it to 0.  
**Unconfirmed Possibility**: No neighbor changes were observed, but the rules might involve neighbors if triggered by other conditions (not tested here).  

---

## Glyph g3  
**Observed Rule**: Clicking a g3 cell with value **0** toggles its value and the **down neighbor** (if in bounds).  
**Evidence**:  
- Step 2: Clicking A (g3, value 0) changed A to 1 and toggled D (down neighbor) from 0→1.  
**Unconfirmed Possibility**: The rule for g3 when clicking a **1** is unknown (not tested in this trajectory).  

---

## Application Procedure  
1. **Identify the clicked cell's glyph and its value (0 or 1)** before the click.  
2. **Apply the glyph-specific rule**:  
   - **g1/g2**: [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle cell's value]  
   - **g3**: If the cell was 0, toggle itself using [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle cell's value] and toggle its down neighbor (if in bounds).  
3. **Clip changes at board boundaries** (e.g., no down neighbor for bottom row cells).  
4. **Apply all changes simultaneously** using the original board state.  

**Note**: This skill is based on the observed trajectory. Untested cases (e.g., g3 on 1, neighbor effects for g1/g2) remain unresolved.
