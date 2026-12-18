---
name: state-prediction-p01-h01
description: |
  Skill for Instance P01 with reused toggle operation
---

### Skill for Instance P01

#### **Glyph g1 (e.g., A, H)**
- **Rule**: [reuse skill: toggle-clicked-cell | when: g1 cell clicked | provides: base toggle operation]  
- **Evidence**:  
  - Clicking **H** (g1, 0) → H becomes 1 (no neighbor changes).  
  - Clicking **A** (g1, 1) → A becomes 0 (no neighbor changes).  
- **Applicability**: Always applies to g1 cells, regardless of their original value.  
- **Unresolved**: No evidence for cases where g1 cells are clicked when their neighbors are 0 or 1.  

---

#### **Glyph g2 (e.g., E, F, G)**
- **Rule**: [reuse skill: toggle-clicked-cell | when: g2 cell clicked | provides: base toggle operation]  
- **Evidence**:  
  - Clicking **E** (g2, 0) → E becomes 1 (no neighbor changes).  
- **Applicability**: Always applies to g2 cells, regardless of their original value.  
- **Unresolved**: No evidence for cases where g2 cells are clicked when their neighbors are 0 or 1.  

---

#### **Glyph g3 (e.g., B, D, C, F, etc.)**
- **Rule**:  
  1. [reuse skill: toggle-clicked-cell | when: g3 cell clicked | provides: base toggle operation]  
  2. If the original value was **1**, toggle the cell to its **left** (if it exists).  
- **Evidence**:  
  - Clicking **B** (g3, 1) → B becomes 0 and **A** (left neighbor) becomes 1.  
  - Clicking **D** (g3, 1) → D becomes 0 (no left neighbor, so no effect on neighbors).  
- **Applicability**: Applies to g3 cells when the clicked cell is **1**. If the clicked cell is **0**, no neighbor changes are observed (no evidence for this case).  
- **Unresolved**: No evidence for g3 cells clicked when they are 0.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **g1** or **g2**:  
     [reuse skill: toggle-clicked-cell | when: g1/g2 cell clicked | provides: base toggle operation]  
   - For **g3**:  
     - [reuse skill: toggle-clicked-cell | when: g3 cell clicked | provides: base toggle operation]  
     - If the original value was **1**, toggle the cell to its **left** (if it exists).  
4. **Ensure no chained clicks** or boundary clipping (e.g., left neighbor of column 1 is ignored).  

### **Unresolved Cases**
- **g3 when clicked as 0**: No evidence to determine neighbor behavior.  
- **g1/g2 with neighbor interactions**: No observed cases to infer neighbor rules.
