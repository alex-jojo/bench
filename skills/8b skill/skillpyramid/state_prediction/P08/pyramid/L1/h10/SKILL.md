---
name: state-prediction-p08-h10
description: |
  Skill for P08: Glyph Transition Rules with Reused Toggle Operation
---

### Skill for P08: Glyph Transition Rules with Reused Toggle Operation

#### **g1 Rule**
- **Condition:** Clicking a g1 cell when it is **0**.
- **Effect:** 
  - [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: flip cell]
  - If the cell below the clicked cell is **0**, flip it (0 → 1).
- **Evidence:** 
  - **Step 1 (E, g1):** E (0) → 1; H (0) → 1 (cell below E).
  - **Step 2 (B, g1):** B (0) → 1; E (1) remains unchanged (cell below B was 1, so no flip).

#### **g2 Rule**
- **Condition:** Clicking a g2 cell when it is **1**.
- **Effect:** 
  - [reuse skill: toggle-cell-value | when: clicking g2 cell and value is 1 | provides: flip cell]
- **Evidence:** 
  - **Step 4 (G, g2):** G (1) → 0.

#### **g3 Rule**
- **Condition:** Clicking a g3 cell when it is **0**.
- **Effect:** 
  - [reuse skill: toggle-cell-value | when: clicking g3 cell and value is 0 | provides: flip cell]
- **Evidence:** 
  - **Step 3 (F, g3):** F (0) → 1.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (e.g., g1, g2, g3) and its **original value** (0 or 1).
2. **Apply the rule for the glyph**:
   - **g1:** 
     - [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: flip cell]
     - If the cell below is **0**, flip it.
   - **g2:** 
     - [reuse skill: toggle-cell-value | when: clicking g2 cell and value is 1 | provides: flip cell]
   - **g3:** 
     - [reuse skill: toggle-cell-value | when: clicking g3 cell and value is 0 | provides: flip cell]
3. **Simultaneously update all affected cells** using the **original board state** before the click.
4. **Clip at board boundaries** (e.g., no cell below a top-row cell).

---

### **Unresolved Cases**
- **g1 Rule Ambiguity:** The rule for g1 depends on the state of the cell below. While the observed steps align with this, no explicit test case exists for a g1 cell with a **1** in the cell below. Further experimentation would clarify if the rule applies differently in such scenarios.
- **Boundary Conditions:** The rules assume cells below exist. For cells in the bottom row (e.g., H, I), the "cell below" is undefined, so no flip occurs. This is consistent with the observed behavior in Step 2 (B is in row 1, and E is in row 2; no boundary issues).
