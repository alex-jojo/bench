---
name: state-prediction-p02-h04
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1 (Glyph: g1)**  
**Rule:**  
- **When clicked on a 0 cell (original state 0):**  
  - The cell flips to 1.  
  - **Neighbors are unchanged** (no modifications to adjacent cells).  

**Supporting Evidence:**  
- **Trajectory H04, Step 1:** Clicking **A (g1, 0)** changes A to 1. Neighbors **B (1)** and **D (0)** remain unchanged.  
- **Trajectory H04, Step 4:** Clicking **C (g2, 0)** does not affect neighbors (B and F remain 1 and 0, respectively).  

**Unresolved Cases:**  
- No data exists for **g1 when clicked on 1**. Rules for this scenario are not determined.

---

#### **g2 (Glyph: g2)**  
**Rule:**  
- **When clicked on a 0 cell (original state 0):**  
  - The cell flips to 1.  
  - **Neighbors are unchanged** (no modifications to adjacent cells).  

**Supporting Evidence:**  
- **Trajectory H04, Step 2:** Clicking **E (g2, 0)** changes E to 1. Neighbors **D (0)**, **F (0)**, **B (1)**, and **H (1)** remain unchanged.  
- **Trajectory H04, Step 4:** Clicking **C (g2, 0)** changes C to 1. Neighbors **B (1)** and **F (0)** remain unchanged.  

**Unresolved Cases:**  
- No data exists for **g2 when clicked on 1**. Rules for this scenario are not determined.

---

#### **g3 (Glyph: g3)**  
**Rule:**  
- **When clicked on a 1 cell (original state 1):**  
  - The cell flips to 0.  
  - **Right neighbor (if exists):**  
    - If the neighbor was 1, it becomes 0.  
    - If the neighbor was 0, it remains 0.  
  - **Up neighbor (if exists):**  
    - If the neighbor was 1, it becomes 0.  
    - If the neighbor was 0, it remains 0.  

**Supporting Evidence:**  
- **Trajectory H04, Step 3:** Clicking **G (g3, 1)** changes G to 0. Neighbors **H (1)** becomes 0 (right), and **D (0)** remains 0 (up).  
- **Trajectory H04, Step 4:** Clicking **C (g2, 0)** does not affect g3.  

**Unresolved Cases:**  
- No data exists for **g3 when clicked on 0**. Rules for this scenario are not determined.

---

### Application Procedure  
To apply the rules:  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original state** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's state.  
4. **For neighbors:**  
   - If the glyph is **g1 or g2**, neighbors are **unchanged**.  
   - If the glyph is **g3**, check the **right and up neighbors** (if they exist) and apply the rule based on their original state.  
5. **Update the board** simultaneously using the original states of all cells.  

**Note:** The rules are derived from the observed transitions in the provided trajectory. Unresolved cases (e.g., g1/g2 when clicked on 1, g3 when clicked on 0) cannot be determined from the given data.
