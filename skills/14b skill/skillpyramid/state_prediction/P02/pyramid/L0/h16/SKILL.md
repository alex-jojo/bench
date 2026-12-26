---
name: state-prediction-p02-h16
description: |
  Skill for Instance P02
---

### Skill for Instance P02

#### Glyph g1
**Evidence:**
- **Clicks on A (g1):**  
  - Step 2: Clicked A (0 → 1). Only A changed.  
  - Step 3: Clicked A (1 → 0). Only A changed.  
- **Click on H (g1):**  
  - Step 1: Clicked H (1 → 0). Only H changed.  

**Rule:**  
When a **g1** button is clicked, it **flips its own value** (0 ↔ 1). No neighbors are affected.  

**Application:**  
To apply this rule, toggle the clicked cell's value. No changes to adjacent cells.  

---

#### Glyph g3
**Evidence:**
- **Clicks on B (g3):**  
  - **Step 4:** Clicked B (0 → 1). Only B changed.  
  - **Step 5:** Clicked B (1 → 0). B, C (right), and D (down-left) all flipped.  

**Rule:**  
When a **g3** button is clicked:  
- If the **original value is 0**, flip the cell itself.  
- If the **original value is 1**, flip the cell itself, its **right neighbor**, and its **down-left neighbor**.  

**Application:**  
- Check the clicked cell's original value.  
- If 0: toggle the cell.  
- If 1: toggle the cell, its right neighbor (if exists), and its down-left neighbor (if exists).  

---

#### Glyph g2
**Evidence:**  
No clicks on buttons D, E, or F (g2) in the provided trajectory. The only observed change to a g2 cell (D) occurred due to a click on a **g3** button (B) in step 5.  

**Conclusion:**  
**Insufficient data** to determine the transition rules for **g2**.  

**Application:**  
Rules for g2 cannot be inferred from this trajectory. Further observations are required.  

---

### Summary
- **g1:** Toggle self only.  
- **g3:** Toggle self (and right/down-left neighbors if original value is 1).  
- **g2:** Undetermined based on this trajectory.  

**Trajectory H16** provides clear evidence for g1 and g3 but no data for g2.
