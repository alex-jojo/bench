---
name: state-prediction-p09-h19
description: |
  Skill for Instance P09
---

### Skill for Instance P09

#### Glyph g1  
**Evidence:**  
- **Click on D (g1, 0):** Flips D (0→1), E (1→0), and G (1→0).  
- **Click on E (g1, 1):** Flips E (1→0) only.  
- **Click on D (g1, 1):** Flips D (1→0) and E (1→0).  

**Rule:**  
When a **g1** button is clicked:  
- **If the clicked cell is 0:** Flip the clicked cell, its **right neighbor**, and its **down neighbor**.  
- **If the clicked cell is 1:** Flip the clicked cell to 0. Additionally, for each neighbor:  
  - If the neighbor was **1**, flip it to 0.  
  - If the neighbor was **0**, leave it unchanged.  

**Application:**  
- Clicking g1 on 0 triggers a flip of the cell and its right/down neighbors.  
- Clicking g1 on 1 flips the cell to 0 and only affects neighbors that were originally 1.  

#### Glyph g3  
**Evidence:**  
- **Click on B (g3, 0):** Flips B (0→1) and its **down neighbor E (0→1)**.  
- **Click on B (g3, 1):** Flips B (1→0) only.  

**Rule:**  
When a **g3** button is clicked:  
- **If the clicked cell is 0:** Flip the clicked cell and its **down neighbor**.  
- **If the clicked cell is 1:** Flip the clicked cell to 0 only.  

**Application:**  
- Clicking g3 on 0 flips the cell and its down neighbor.  
- Clicking g3 on 1 flips the cell to 0 without affecting neighbors.  

#### Glyph g2  
**Evidence:**  
- **Click on C (g2, 1):** Flips C (1→0) only.  

**Rule:**  
When a **g2** button is clicked:  
- **If the clicked cell is 1:** Flip the clicked cell to 0.  
- **If the clicked cell is 0:** Unobserved in this trajectory.  

**Application:**  
- Clicking g2 on 1 flips the cell to 0.  
- No data available for g2 clicked on 0.  

---

### Summary  
- **g1** and **g3** rules are fully determined by the trajectory.  
- **g2** has limited evidence (only observed when clicked on 1).  
- Rules apply to all cells, respecting board boundaries (no out-of-bounds changes).  
- Changes are applied simultaneously using the original board state.  

**Trajectory IDs Cited:** H19 (all steps).
