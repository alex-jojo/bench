---
name: state-prediction-p04-h20
description: |
  Provisional Skill for Instance P04
---

### Provisional Skill for Instance P04

#### Glyph g1
**Observations**:  
- Clicking **D** (g1, 0) toggles it to 1.  
- Clicking **I** (g1, 1) toggles it to 0.  
- Clicking **D** (g1, 0) again toggles it to 1.  

**Rule**:  
When a **g1** cell is clicked, it **toggles itself** (0 → 1 or 1 → 0), regardless of its current value. Neighboring cells are unaffected.  

**Supporting Evidence**:  
- Trajectory H20, steps 1 and 5: Clicking g1 cells (D and I) toggled only the clicked cell.  
- No evidence of neighbor effects for g1 in this trajectory.  

---

#### Glyph g2
**Observations**:  
- Clicking **F** (g2, 1) toggles it to 0.  
- Clicking **B** (g2, 0) toggles itself (B) and the cell to the right (C).  
- Clicking **F** (g2, 0) toggles only itself (no right neighbor exists).  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell is **1**, it **toggles itself**.  
- If the cell is **0**, it **toggles itself and the cell to the right** (if within board boundaries).  

**Supporting Evidence**:  
- Trajectory H20, steps 2, 6, and 7:  
  - Clicking **F** (g2, 1) toggled only F.  
  - Clicking **B** (g2, 0) toggled B and C.  
  - Clicking **F** (g2, 0) toggled only F (right boundary).  

---

#### Glyph g3
**Observations**:  
- Clicking **E** (g3, 1) changes the entire row 2 to 0s (D, E, F).  

**Rule**:  
When a **g3** cell is clicked:  
- If the cell is **1**, **all cells in the same row are set to 0**.  
- If the cell is **0**, the rule is **untested** (no evidence in this trajectory).  

**Supporting Evidence**:  
- Trajectory H20, step 3: Clicking **E** (g3, 1) set row 2 to 0s.  
- No data for g3 when it is 0.  

---

### Application Procedure  
To apply the rules:  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) before the click.  
3. **Apply the rule** for the glyph and value:  
   - **g1**: Toggle the clicked cell.  
   - **g2**: Toggle the clicked cell and its right neighbor (if within bounds).  
   - **g3**: If the cell is 1, set all cells in the same row to 0.  

**Uncertainty**:  
- The rule for **g3 when it is 0** is **untested** in this trajectory.  
- The rule for **g3 when it is 1** is inferred from a single step, so it may not generalize to all cases.  

**Trajectory IDs**:  
- **H20**: Steps 1–7 provide evidence for all three glyphs.
