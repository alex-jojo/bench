---
name: state-prediction-p12-h17
description: |
  Skill for Instance P12: Glyph Transition Rules
---

# Skill for Instance P12: Glyph Transition Rules

## Glyph g1
**Observed Rule**:  
- When clicked on a **0**, toggles **itself** (no neighbors).  
- When clicked on a **1**, toggles **itself**, the **cell to the right**, and the **cell below**.  

**Evidence**:  
- **Step 1**: Clicking B (g1, value 0) changed only B (from 0 → 1).  
- **Step 4**: Clicking B (g1, value 1) changed B (1 → 0), C (0 → 1), and E (0 → 1).  

**Application**:  
- If the clicked cell is **0**: [reuse skill: cell-toggle | when: cell value is 0 | provides: toggle cell value]  
- If the clicked cell is **1**: [reuse skill: cell-toggle | when: cell value is 1 | provides: toggle cell value], then also toggle the cell to the right and the cell below (clip at board boundaries).  

---

## Glyph g2
**Observed Rule**:  
- When clicked on a **1**, toggles **itself** and the **cell above**.  

**Evidence**:  
- **Step 2**: Clicking D (g2, value 1) changed D (1 → 0) and A (1 → 0).  

**Unresolved Cases**:  
- No observations for g2 clicked on **0**. Cannot confirm behavior for 0.  

**Application**:  
- If the clicked cell is **1**: [reuse skill: cell-toggle | when: cell value is 1 | provides: toggle cell value], then also toggle the cell above (if exists).  
- If the cell is **0**, rule is **unknown** (no data in this trajectory).  

---

## Glyph g3
**Observed Rule**:  
- When clicked on a **0**, toggles **itself** (no neighbors).  

**Evidence**:  
- **Step 3**: Clicking H (g3, value 0) changed only H (0 → 1).  

**Unresolved Cases**:  
- No observations for g3 clicked on **1**. Cannot confirm behavior for 1.  

**Application**:  
- If the clicked cell is **0**: [reuse skill: cell-toggle | when: cell value is 0 | provides: toggle cell value]  
- If the cell is **1**, rule is **unknown** (no data in this trajectory).  

---

## Notes
- Rules apply **simultaneously** using the **original board state**.  
- Changes are **clipped at board boundaries** (e.g., no wrap-around).  
- **No chained clicks** are triggered (e.g., toggling a neighbor does not automatically trigger further clicks).  
- **Terminal reward** depends on matching the goal, but individual steps are evaluated independently.  

**Unresolved Cases**:  
- g2 and g3 behavior when clicked on **0** or **1** (respectively) is not tested in this trajectory. Alternative explanations are possible.
