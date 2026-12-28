---
name: state-prediction-p02-h01
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1**
- **Rule**: When the clicked cell is **1**, it **flips** (0 becomes 1 and 1 becomes 0). No other cells are affected.
- **Supporting Evidence**:
  - **Step 4**: Clicking **F** (g1, value 1) changes **F** from 1 → 0. No other cells are modified.
  - **Step 5**: Clicking **A** (g1, value 1) changes **A** from 1 → 0. No other cells are modified.
- **Application Procedure**:
  - If a cell with glyph **g1** is clicked and its value is **1**, it flips. No neighbors are affected.

---

#### **Glyph g2**
- **Rule**: When the clicked cell is **1**, it **flips**. No other cells are affected.
- **Supporting Evidence**:
  - **Step 1**: Clicking **E** (g2, value 1) changes **E** from 1 → 0. No other cells are modified.
- **Application Procedure**:
  - If a cell with glyph **g2** is clicked and its value is **1**, it flips. No neighbors are affected.

---

#### **Glyph g3**
- **Rule**: When the clicked cell is **1**, it **flips**. If the clicked cell has a **right neighbor**, that neighbor also **flips**.
- **Supporting Evidence**:
  - **Step 2**: Clicking **I** (g3, value 1) changes **I** from 1 → 0. No right neighbor (column 3), so only **I** is modified.
  - **Step 3**: Clicking **G** (g3, value 1) changes **G** from 1 → 0 and **H** (right neighbor) from 1 → 0.
- **Application Procedure**:
  - If a cell with glyph **g3** is clicked and its value is **1**, it flips. If the cell has a right neighbor, that neighbor also flips.

---

### **Unresolved Cases**
- **Glyph g2**: No evidence of a **g2** cell being clicked with value **0**, so the rule for **g2** when the clicked cell is **0** is **uncertain**. The rule is based solely on the observed flip when the clicked cell is **1**.
- **Glyph g1**: No evidence of a **g1** cell being clicked with value **0**, so the rule for **g1** when the clicked cell is **0** is **uncertain**. The rule is based solely on the observed flip when the clicked cell is **1**.

---

### **Summary of Rules**
- **g1**: Flip the clicked cell if it is **1**. No neighbors affected.
- **g2**: Flip the clicked cell if it is **1**. No neighbors affected.
- **g3**: Flip the clicked cell if it is **1**. If the cell has a right neighbor, flip that neighbor.
