---
name: state-prediction-p06-h13
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### Glyph g1
**Evidence:** No clicks on g1 cells (E, G, I) occurred in the provided trajectory. The only observed changes to g1 cells (E, G, I) were caused by clicks on other glyphs (e.g., clicking H (g2) flipped E from 1 to 0).  
**Conclusion:** Insufficient data to determine the transition rule for g1. The rule for g1 is **unknown** based on the provided trajectory.

---

#### Glyph g2
**Evidence:**  
- **Step 2:** Clicked H (g2, original value 0).  
  - **Clicked cell (H):** Flipped from 0 to 1.  
  - **Up neighbor (E):** Flipped from 1 to 0.  
  - **Left neighbor (G):** Flipped from 0 to 1.  
  - **Right neighbor (I):** Unchanged (remained 1).  

**Rule:** When a **g2** button is clicked and is in state **0**, it flips:  
- The **clicked cell** (self),  
- The **up neighbor**, and  
- The **left neighbor**.  
**Conditions:**  
- **Clicked value:** 0.  
- **Neighbor values:** Original values determine their final state via the neighbor_table (e.g., (0,1) → 0, (0,0) → 1).  

**Unresolved Cases:**  
- No clicks on g2 cells in state **1** occurred in the trajectory. The rule for g2 when clicked on **1** is **unknown**.

---

#### Glyph g3
**Evidence:**  
- **Step 1:** Clicked F (g3, original value 0).  
  - Only **F** flipped from 0 to 1.  
- **Step 4:** Clicked F (g3, original value 1).  
  - Only **F** flipped from 1 to 0.  

**Rule:** When a **g3** button is clicked, it **flips only the clicked cell**, regardless of its original value (0 or 1).  
**Conditions:**  
- **Clicked value:** 0 or 1.  
- **Neighbors:** No changes occur to neighboring cells.  

**Unresolved Cases:** None. The rule is fully determined by the provided trajectory.

---

### Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the corresponding rule** for the glyph:  
   - **g1:** Rule unknown. Cannot be applied.  
   - **g2:** If clicked value is **0**, flip the clicked cell, up neighbor, and left neighbor.  
   - **g3:** Flip only the clicked cell.  
4. **Update the board** using the original state and apply changes simultaneously.  
5. **Clip at board boundaries** (no out-of-bounds changes).  

**Note:** The rule for g2 when clicked on **1** is not observed in the trajectory and remains **untested**. The rule for g1 is **unresolved** due to lack of data.
