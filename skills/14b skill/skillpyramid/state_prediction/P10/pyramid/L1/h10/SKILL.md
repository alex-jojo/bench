---
name: state-prediction-p10-h10
description: |
  Skill for Instance P10 with reusable toggle operation
---

### Skill for Instance P10

#### Glyph g1
**Evidence**:  
- **Trajectory H10, Step 3**: Clicking **B (g1)** (value 1) flipped it to 0. No neighbors changed.  
- **Trajectory H10, Step 4**: Clicking **H (g1)** (value 0) flipped it to 1. No neighbors changed.  

**Rule**:  
[reuse skill: toggle-clicked-cell-value | when: clicking g1 cell | provides: toggles cell value (0 ↔ 1) without neighbor effects]

**Application**:  
When a **g1** cell is clicked, delegate to the shared `toggle-clicked-cell-value` operation to invert its value. This operation handles the toggle and ensures no neighbor modifications occur.

---

#### Glyph g2
**Evidence**:  
- **Trajectory H10, Step 1**: Clicking **F (g2)** (value 1) flipped it to 0. No neighbors changed.  

**Rule**:  
[reuse skill: toggle-clicked-cell-value | when: clicking g2 cell | provides: toggles cell value (0 ↔ 1) without neighbor effects]

**Application**:  
When a **g2** cell is clicked, delegate to the shared `toggle-clicked-cell-value` operation to invert its value. This operation handles the toggle and ensures no neighbor modifications occur.

---

#### Glyph g3
**Evidence**:  
- **Trajectory H10, Step 2**: Clicking **A (g3)** (value 0) flipped it to 1. No neighbors changed.  

**Rule**:  
[reuse skill: toggle-clicked-cell-value | when: clicking g3 cell | provides: toggles cell value (0 ↔ 1) without neighbor effects]

**Application**:  
When a **g3** cell is clicked, delegate to the shared `toggle-clicked-cell-value` operation to invert its value. This operation handles the toggle and ensures no neighbor modifications occur.

---

### Notes on Uncertainty
- The observed transitions only involve the **clicked cell** changing. No evidence of neighbor effects was found in the given trajectory.  
- The problem statement notes that **same-glyph rules may differ based on clicked cell value (0/1)**, but the provided data does not include cases where this distinction affects outcomes.  
- **Unresolved Case**: If a **g1/g2/g3** cell is clicked in a different context (e.g., with neighbors in specific states), the rule might involve neighbor updates. However, this cannot be confirmed from the current data.  

**Summary**:  
All three glyphs delegate to the shared `toggle-clicked-cell-value` operation for flipping the clicked cell’s value (0 ↔ 1) without affecting neighbors. This behavior is consistent across the observed steps, though further data would be needed to confirm or refute potential neighbor interactions.
