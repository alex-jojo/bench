---
name: state-prediction-p10-h18
description: |
  Skill for Instance P10 with reused toggle operation
---

# Skill for Instance P10

## Glyph g1
**Rule**: When a g1 cell is clicked and its value is **1**, it flips **itself** using a shared operation.  
**Evidence**:  
- **Step 2**: Clicking D (g1, value 1) flipped D from 1 to 0.  
- **Step 5**: Clicking B (g1, value 1) flipped B from 1 to 0.  
**Unresolved**: No observations of g1 clicked when its value is 0.  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: clicked cell is 1 | provides: toggle cell value]  
If a g1 cell is 1 and clicked, flip it using the shared operation. If 0, behavior is unknown.

---

## Glyph g2
**Rule**: When a g2 cell is clicked and its value is **1**, it flips **itself** using a shared operation and the **right neighbor** (if in bounds).  
**Evidence**:  
- **Step 1**: Clicking E (g2, value 1) flipped E (from 1→0) and F (from 0→1).  
- **Step 4**: Clicking F (g2, value 1) flipped F (from 1→0), with no right neighbor to affect.  
**Unresolved**: No observations of g2 clicked when its value is 0.  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: clicked cell is 1 | provides: toggle cell value]  
If a g2 cell is 1 and clicked, flip it using the shared operation and its right neighbor (if valid). If 0, behavior is unknown.

---

## Glyph g3
**Rule**: When a g3 cell is clicked and its value is **0**, it flips **itself** using a shared operation and the **left neighbor** (if in bounds).  
**Evidence**:  
- **Step 3**: Clicking C (g3, value 0) flipped C (from 0→1) and B (from 0→1).  
**Unresolved**: No observations of g3 clicked when its value is 1.  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: clicked cell is 0 | provides: toggle cell value]  
If a g3 cell is 0 and clicked, flip it using the shared operation and its left neighbor (if valid). If 1, behavior is unknown.  

---

### Summary
The rules for g1, g2, and g3 are partially established based on the trajectory. For **g1** and **g2**, only the behavior when the clicked cell is **1** is confirmed. For **g3**, only the behavior when the clicked cell is **0** is confirmed. All rules apply **simultaneously** using the original board state, with boundary clipping. Unresolved cases require further observations.
