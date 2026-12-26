---
name: state-prediction-p05-h13
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### **Glyph g2**
- **Observed Rule**: Clicking a **g2** cell toggles its value (0 → 1 or 1 → 0) **independently of its current state**.  
- **Supporting Evidence**:  
  - **Step 1**: Clicking G (g2, value 0) → toggled to 1.  
  - **Step 3**: Clicking G (g2, value 1) → toggled to 0.  
  - **Step 4**: Clicking A (g2, value 1) → toggled to 0.  
  - **Step 8**: Clicking A (g2, value 0) → toggled to 1.  
- **Application**: When a **g2** cell is clicked, **only that cell** is toggled. No neighboring cells are affected.  

---

#### **Glyph g1**
- **Observed Rule**: Clicking a **g1** cell that is **0** toggles it to **1**.  
- **Supporting Evidence**:  
  - **Step 5**: Clicking B (g1, value 0) → toggled to 1.  
  - **Step 6**: Clicking H (g1, value 0) → toggled to 1.  
- **Untested Possibility**: The effect of clicking a **g1** cell that is **1** is not observed in the trajectory.  
- **Application**: When a **g1** cell is clicked, **only that cell** is toggled **if it is 0**. The effect for **g1** cells with value **1** remains **unconfirmed**.  

---

#### **Glyph g3**
- **Observed Rule**: Clicking a **g3** cell that is **1** toggles it to **0**.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking D (g3, value 1) → toggled to 0.  
- **Untested Possibility**: The effect of clicking a **g3** cell that is **0** is not observed in the trajectory.  
- **Application**: When a **g3** cell is clicked, **only that cell** is toggled **if it is 1**. The effect for **g3** cells with value **0** remains **unconfirmed**.  

---

### Notes
- **Boundary Clipping**: All changes are applied **simultaneously** using the original board state. Neighboring cells are **not affected** in the observed cases.  
- **Unresolved Cases**:  
  - **g1** (value 1) and **g3** (value 0) transitions are **untested**.  
  - The rules for **g1** and **g3** may involve neighbor interactions when clicked on **1** or **0**, but this is **not confirmed** by the provided data.  
- **Generalization**: The rules for **g2** are **fully confirmed** and can be applied to other boards. For **g1** and **g3**, only the **observed transitions** are reliable.
