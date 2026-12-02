

### Skill for Instance P06

#### Glyph g1 (Buttons E, G, I)
**Rule:**  
- **If the clicked cell is 1:** Toggle itself, the cell to the **right**, and the cell **below**.  
- **If the clicked cell is 0:** Toggle itself and the cell to the **right** (if within bounds).  

**Supporting Evidence:**  
- **H03:** Clicking E (1) toggled E, F (right), and H (below).  
- **H18:** Clicking G (0) toggled G and H (right).  
- **H19:** Clicking E (1) toggled E, F (right), and H (below).  

**Application:**  
When clicking a g1 button:  
1. Check the value of the clicked cell (0 or 1).  
2. If **1**, toggle itself, the cell to the right (if exists), and the cell below (if exists).  
3. If **0**, toggle itself and the cell to the right (if exists).  

---

#### Glyph g2 (Buttons A, C, H)  
**Rule:**  
- **Always toggle itself and the cell to the left** (if within bounds), **regardless of the clicked cell's value (0 or 1)**.  

**Supporting Evidence:**  
- **H01:** Clicking C (1) toggled C and B (left).  
- **H02:** Clicking C (0) toggled C and B (left).  
- **H10:** Clicking A (0) toggled A (no left cell).  

**Application:**  
When clicking a g2 button:  
1. Toggle the clicked cell.  
2. Toggle the cell to the **left** (if it exists).  

---

#### Glyph g3 (Buttons B, D, F)  
**Rule:**  
- **If the clicked cell is 0:** Toggle itself and the cell to the **right** (if within bounds).  
- **If the clicked cell is 1:** Toggle only itself.  

**Supporting Evidence:**  
- **H01:** Clicking B (0) toggled B and C (right).  
- **H03:** Clicking B (1) toggled only B.  
- **H06:** Clicking F (0) toggled F (no right cell).  

**Application:**  
When clicking a g3 button:  
1. Check the value of the clicked cell.  
2. If **0**, toggle itself and the cell to the **right** (if exists).  
3. If **1**, toggle only itself.  

---

### Notes on Boundaries and Simultaneity  
- Changes are applied **simultaneously** using the original board state.  
- **Clip at board boundaries**: No out-of-bounds cells are toggled.  
- **No chained clicks**: Only the clicked cell and its specified neighbors are affected.  

This skill applies to all boards with the same glyph assignments and transition rules. Unresolved cases (e.g., diagonal interactions) are not observed in the provided trajectories.