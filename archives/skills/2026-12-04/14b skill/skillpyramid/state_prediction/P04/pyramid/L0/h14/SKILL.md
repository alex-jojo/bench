---
name: state-prediction-p04-h14
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### Glyph g1
**Rule:**  
When a cell with glyph **g1** is clicked and its value is **1**, it toggles **only itself** to **0**.  
- **Evidence:**  
  - Step 4: Clicking **D** (g1, value 1) changed D from 1 to 0, with no changes to neighbors (A, E, G).  
  - Step 6: Clicking **I** (g1, value 1) changed I from 1 to 0, with no changes to neighbors (F, H).  
- **Unresolved Cases:**  
  - No observations where a **g1** cell with value **0** is clicked. The rule for **0** remains untested.

#### Glyph g2
**Rule:**  
- If a **g2** cell is clicked and its value is **0**, it toggles **itself and its right neighbor** (if within bounds).  
- If a **g2** cell is clicked and its value is **1**, it toggles **only itself** to **0**.  
- **Evidence:**  
  - Step 1: Clicking **F** (g2, value 0) toggled F from 0 to 1 (no right neighbor exists).  
  - Step 2: Clicking **B** (g2, value 0) toggled B from 0 to 1 and its right neighbor **C** from 0 to 1.  
  - Step 3: Clicking **F** (g2, value 1) toggled F from 1 to 0 (no changes to neighbors).  
  - Step 7: Clicking **F** (g2, value 0) toggled F from 0 to 1 (no right neighbor).  
- **Unresolved Cases:**  
  - No observations where a **g2** cell with value **0** is clicked in a position with no right neighbor (e.g., column 3). The rule for such cases is untested.

#### Glyph g3
**Rule:**  
When a cell with glyph **g3** is clicked and its value is **1**, it toggles **only itself** to **0**.  
- **Evidence:**  
  - Step 5: Clicking **E** (g3, value 1) toggled E from 1 to 0, with no changes to neighbors (B, D, F, H).  
- **Unresolved Cases:**  
  - No observations where a **g3** cell with value **0** is clicked. The rule for **0** remains untested.

---

### Application Procedure
1. **Identify the clicked cell's glyph and value** (0 or 1) from the current board state.  
2. **Apply the glyph-specific rule:**  
   - **g1:** Toggle the cell itself if it is **1**.  
   - **g2:** Toggle the cell and its right neighbor if it is **0**; toggle only the cell if it is **1**.  
   - **g3:** Toggle the cell itself if it is **1**.  
3. **Clip changes at board boundaries** (e.g., ignore right neighbor for column 3).  
4. **Update the board state simultaneously** using the original values before any clicks.  

**Note:** Rules for **g1** and **g3** when clicked on **0** are untested and require further observations.
