---
name: state-prediction-p04-h01
description: |
  Skill: State Transition Rules for Glyphs g1, g2, g3
---

### Skill: State Transition Rules for Glyphs g1, g2, g3

#### **g1:**
- **Observed Rule:** When a **g1** cell is **1** before clicking, it flips to **0**, and the **cell to the right** also flips to **0**.  
- **Supporting Evidence:**  
  - **Step 4 (click D, g1):** Before: D=1, E=0. After: D=0, E=0.  
- **Application:**  
  - Clicking a **g1** cell with value **1** flips it to **0** and the cell to its right (if in bounds) to **0**.  
- **Unresolved Cases:**  
  - No evidence exists for clicking a **g1** cell with value **0**. The effect of such a click is **unknown**.  

---

#### **g2:**
- **Observed Rule:** When a **g2** cell is **1** before clicking, it flips to **0**, and the **cell to the right** flips to **1**.  
- **Supporting Evidence:**  
  - **Step 1 (click H, g2):** Before: H=1, I=0. After: H=0, I=1.  
- **Application:**  
  - Clicking a **g2** cell with value **1** flips it to **0** and the cell to its right (if in bounds) to **1**.  
- **Unresolved Cases:**  
  - No evidence exists for clicking a **g2** cell with value **0**. The effect of such a click is **unknown**.  

---

#### **g3:**
- **Observed Rule:** When a **g3** cell is **1** before clicking, it flips to **0**, and the **cell to the left** flips to **1**.  
- **Supporting Evidence:**  
  - **Step 2 (click E, g3):** Before: E=1, D=0. After: E=0, D=1.  
  - **Step 3 (click C, g3):** Before: C=1, B=0. After: C=0, B=1.  
- **Application:**  
  - Clicking a **g3** cell with value **1** flips it to **0** and the cell to its left (if in bounds) to **1**.  
- **Unresolved Cases:**  
  - No evidence exists for clicking a **g3** cell with value **0**. The effect of such a click is **unknown**.  

---

### Notes:
- **Boundary Handling:** Changes are **clipped at board boundaries** (e.g., clicking the rightmost cell affects no cell to the right).  
- **Simultaneity:** All changes are applied **simultaneously** using the **original board state** before the click.  
- **Chained Clicks:** No chained effects are triggered; only the immediate rule applies.  
- **Limitations:** The rules are derived from a single trajectory (H01) and are **conditional on the clicked cell being 1**. Effects for **0** are untested and **not confirmed**.
