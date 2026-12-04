---
name: state-prediction-p06-h13
description: |
  Provisional Skill for Instance P06
---

# Provisional Skill for Instance P06

## Glyph g1
**Observations**: No clicks on g1 cells in the provided trajectory (E, G, I are g1 but not clicked).  
**Inference**: No evidence to determine transition rules for g1.  
**Unresolved Cases**: Cannot confirm or rule out any specific behavior for g1.  

---

## Glyph g2
**Observations**:  
- **Step 2**: Clicking H (g2, value 0) changed H (0→1), E (1→0), and G (0→1).  
**Inference**:  
- When a **g2 cell is 0**, clicking it toggles **the cell itself, its up neighbor, and its left neighbor**.  
- **Boundary handling**: No out-of-bounds neighbors (e.g., row 1 or column 1) were clipped in this case.  
**Unresolved Cases**:  
- No data on g2 cells with value 1. Cannot confirm if the rule differs for g2=1.  

---

## Glyph g3
**Observations**:  
- **Step 1**: Clicking F (g3, value 0) changed F (0→1).  
- **Step 3**: Clicking D (g3, value 1) changed D (1→0).  
- **Step 4**: Clicking F (g3, value 1) changed F (1→0).  
**Inference**:  
- When a **g3 cell is clicked**, it toggles **only itself** (0↔1), regardless of its initial value.  
- **Boundary handling**: No neighboring cells affected in observed cases.  
**Unresolved Cases**:  
- No data on whether g3=1 affects neighbors differently (e.g., in other scenarios).  

---

## Application Procedure
1. **For g2**: When clicking a g2 cell with value 0, toggle the cell, its up neighbor (if exists), and its left neighbor (if exists).  
2. **For g3**: When clicking a g3 cell, toggle only the cell itself.  
3. **For g1**: No rules inferred; avoid assumptions.  

**Cited Trajectory**: H13 (steps 1–4).  
**Uncertainty**: Rules for g1 and potential g2=1 behavior remain untested.
