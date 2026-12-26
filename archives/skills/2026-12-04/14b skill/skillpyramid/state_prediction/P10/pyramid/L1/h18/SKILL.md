---
name: state-prediction-p10-h18
description: |
  Skill for Instance P10 with shared toggle operation
---

### Skill for Instance P10

#### Glyph g1  
**Observed Rule**:  
When a **g1** cell is clicked **and its value is 1**, it **triggers a self-toggle** via shared operation.  

**Evidence**:  
- **Step 2**: Clicking **D (g1, value 1)** triggered self-toggle (1 → 0).  
- **Step 5**: Clicking **B (g1, value 1)** triggered self-toggle (1 → 0).  

**Unresolved Cases**:  
- No evidence for **g1 clicked on 0** (effect unknown).  

---

#### Glyph g2  
**Observed Rule**:  
When a **g2** cell is clicked **and its value is 1**, it **triggers a self-toggle** via shared operation and **flips the cell to its right** (if in bounds).  

**Evidence**:  
- **Step 1**: Clicking **E (g2, value 1)** triggered self-toggle (1 → 0) and flipped **F** (0 → 1).  
- **Step 4**: Clicking **F (g2, value 1)** triggered self-toggle (1 → 0) (no cell to the right).  

**Unresolved Cases**:  
- No evidence for **g2 clicked on 0** (effect unknown).  

---

#### Glyph g3  
**Observed Rule**:  
When a **g3** cell is clicked **and its value is 0**, it **triggers a self-toggle** via shared operation and **flips the cell to its left** (if in bounds).  

**Evidence**:  
- **Step 3**: Clicking **C (g3, value 0)** triggered self-toggle (0 → 1) and flipped **B** (0 → 1).  

**Unresolved Cases**:  
- No evidence for **g3 clicked on 1** (effect unknown).  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value before the click**:  
   - For **g1**: If value is **1**, [reuse skill: toggle-cell-value | when: cell is clicked and value is 1 | provides: toggle cell's value].  
   - For **g2**: If value is **1**, [reuse skill: toggle-cell-value | when: cell is clicked and value is 1 | provides: toggle cell's value], then flip the cell to its **right** (if in bounds).  
   - For **g3**: If value is **0**, [reuse skill: toggle-cell-value | when: cell is clicked and value is 0 | provides: toggle cell's value], then flip the cell to its **left** (if in bounds).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip changes at board boundaries** (e.g., no effect for out-of-bounds neighbors).  

**Note**: Rules are based on observed transitions. Unobserved scenarios (e.g., g1/0, g2/0, g3/1) are **not ruled out** but remain **untested**.
