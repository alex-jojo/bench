---
name: state-prediction-p03-h10
description: |
  Skill for Instance P03
---

### Skill for Instance P03

This skill identifies the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the observed trajectory. Rules are inferred from changes in the board state after clicks, with uncertainty noted where evidence is incomplete.

---

#### **g1 (Glyphs: B, H, I)**

**Observed Behavior:**
- **Clicking on a 0** toggles the cell to 1.  
  - **Example:** In **H10-step1**, clicking **I (g1)** (value 0) changed it to 1.  
- **Clicking on a 1** toggles the cell and its **right neighbor** (if it exists).  
  - **Example:** In **H10-step8**, clicking **H (g1)** (value 1) toggled **H** and **I** from 1 to 0.  

**Unresolved Cases:**  
- **H10-step5** and **H10-step6** show no change when clicking **g1** on value 1. This may indicate either an edge case (e.g., no valid right neighbor) or data inconsistencies. No evidence confirms or rules out this behavior definitively.

---

#### **g2 (Glyphs: A, C, F)**

**Observed Behavior:**
- **Clicking on a 1** toggles the cell and its **left neighbor** (if it exists).  
  - **Example:** In **H10-step2**, clicking **C (g2)** (value 1) toggled **C** and **B** from 1 to 0.  
  - **Example:** In **H10-step4**, clicking **A (g2)** (value 1) toggled **A** (no left neighbor, so only **A** changed).  

**Unresolved Cases:**  
- **No evidence** for clicking **g2** on value 0. The rule for this case remains undefined.

---

#### **g3 (Glyphs: D, E, G)**

**Observed Behavior:**
- **Clicking on a 0** toggles the cell to 1.  
  - **Example:** In **H10-step3**, clicking **D (g3)** (value 0) changed it to 1.  

**Unresolved Cases:**  
- **No evidence** for clicking **g3** on value 1. The rule for this case remains undefined.

---

### **Application Procedure**

To apply these rules to a new board:
1. **Identify the glyph** of the clicked cell.
2. **Check its pre-click value** (0 or 1).
3. **Apply the corresponding rule**:
   - **g1**:
     - On **0**: Toggle the cell.
     - On **1**: Toggle the cell and its **right neighbor** (if in bounds).
   - **g2**:
     - On **1**: Toggle the cell and its **left neighbor** (if in bounds).
   - **g3**:
     - On **0**: Toggle the cell.
4. **Update the board simultaneously** using the original state before the click.
5. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).

**Note:** Rules for **g1 on 1** and **g3 on 1** are untested in this trajectory and should be validated with additional data.
