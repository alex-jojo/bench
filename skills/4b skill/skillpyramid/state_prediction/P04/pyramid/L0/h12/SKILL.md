---
name: state-prediction-p04-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked on a cell with value **0 or 1**, the clicked cell **flips** (0→1 or 1→0). **Neighbors are unchanged**.
- **Evidence**: 
  - Clicking **I (g1)** when it was **1** flipped it to **0** (Step 1).
  - Clicking **G (g1)** when it was **0** flipped it to **1** (Step 2).
  - Clicking **I (g1)** again when it was **0** flipped it to **1** (Step 3).
- **Unresolved**: No data for g1 when clicked on a cell with neighbors that change.

#### **Glyph g2**
- **Rule**: When clicked on a cell with value **0**, the clicked cell **flips**. **Neighbors are unchanged**.
- **Evidence**: 
  - Clicking **H (g2)** when it was **0** flipped it to **1** (Step 5).
- **Unresolved**: No data for g2 when clicked on a cell with value **1**.

#### **Glyph g3**
- **Rule**: When clicked on a cell with value **1**, **all neighbors** become **1** (regardless of their original value).
- **Evidence**: 
  - Clicking **C (g3)** when it was **1** caused neighbor **B (0)** to become **1** and **D (1)** to remain **1** (Step 4).
- **Unresolved**: No data for g3 when clicked on a cell with value **0**.

---

### Application Procedure
1. **Click a cell** with glyph **g1**, **g2**, or **g3**.
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the rule** for the glyph:
   - **g1**: Flip the clicked cell. Neighbors remain unchanged.
   - **g2**: If the clicked cell is **0**, flip it. Neighbors remain unchanged.
   - **g3**: If the clicked cell is **1**, set all neighbors to **1**.
4. **Update the board** using the original state before the click, applying changes simultaneously.

---

### Uncertainties
- **g2** and **g3** rules are incomplete due to insufficient data in the observed trajectories. These rules apply only to the cases where the glyphs were clicked on 0 (g2) or 1 (g3), respectively. Other scenarios (e.g., g2 clicked on 1, g3 clicked on 0) remain untested.
