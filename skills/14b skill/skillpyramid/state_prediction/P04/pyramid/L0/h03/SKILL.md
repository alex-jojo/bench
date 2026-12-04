---
name: state-prediction-p04-h03
description: |
  Provisional Skill for Instance P04
---

### Provisional Skill for Instance P04

#### **g1 Transition Rule**
- **Observations**: 
  - Clicking **g1** on a **1** (e.g., step 4: D=1 → E=1) flips the **cell to the right**.
  - Clicking **g1** on a **0** (e.g., step 7: G=0 → G=1) flips the **cell itself** to 1.
- **Rule**: 
  - When a **g1** cell is clicked:
    - If its value is **1**, flip the **cell to the right** (clip at board boundaries).
    - If its value is **0**, flip the **cell itself** to **1**.
- **Evidence**: 
  - Step 4 (click D=1 → E=1), Step 7 (click G=0 → G=1).
- **Uncertainty**: 
  - No evidence for clicking **g1** on a **0** in column 3 (no cell to the right), but the rule still applies.

---

#### **g2 Transition Rule**
- **Observations**: 
  - Clicking **g2** on a **1** (e.g., step 2: B=1 → B=0, C=1) flips the **cell itself** to 0 and the **cell to the right**.
  - Clicking **g2** on a **0** (e.g., step 3: F=0 → F=1) flips the **cell itself** to 1.
- **Rule**: 
  - When a **g2** cell is clicked:
    - If its value is **1**, flip the **cell itself** to **0** and the **cell to the right** (clip at board boundaries).
    - If its value is **0**, flip the **cell itself** to **1**.
- **Evidence**: 
  - Step 2 (click B=1 → B=0, C=1), Step 3 (click F=0 → F=1).
- **Uncertainty**: 
  - No evidence for clicking **g2** on a **0** in column 3 (no cell to the right), but the rule still applies.

---

#### **g3 Transition Rule**
- **Observations**: 
  - Clicking **g3** on a **1** (e.g., steps 1 and 5: E=1 → E=0) flips the **cell itself** to 0.
- **Rule**: 
  - When a **g3** cell is clicked:
    - If its value is **1**, flip the **cell itself** to **0**.
    - If its value is **0**, **no change** (untested).
- **Evidence**: 
  - Step 1 (click E=1 → E=0), Step 5 (click E=1 → E=0).
- **Uncertainty**: 
  - No evidence for clicking **g3** on a **0**. The rule for 0 is **untested** and **not ruled out**.

---

### **Application Procedure**
1. **For g1**: 
   - Check the clicked cell's value.
   - If **1**, flip the **cell to the right** (if exists).
   - If **0**, flip the **cell itself** to **1**.
2. **For g2**: 
   - Check the clicked cell's value.
   - If **1**, flip the **cell itself** to **0** and the **cell to the right** (if exists).
   - If **0**, flip the **cell itself** to **1**.
3. **For g3**: 
   - Check the clicked cell's value.
   - If **1**, flip the **cell itself** to **0**.
   - If **0**, **no change** (assumed based on lack of evidence for alternative behavior).

**Note**: Rules apply **simultaneously** to all clicked cells using the **original board state**. Changes are **applied in parallel** and **do not trigger chained clicks**.
