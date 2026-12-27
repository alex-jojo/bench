

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Overview:**  
Each glyph (g1, g2, g3) triggers a rule where the clicked cell's value flips (0 → 1 or 1 → 0). No changes occur to neighboring cells, regardless of the glyph or the clicked cell's original value. The rules apply independently of the goal or remaining clicks.

---

### **Glyph g1**
**Rule:**  
- When **g1** is clicked, the **clicked cell** flips its value (0 → 1 or 1 → 0).  
- **Neighbors** are **unchanged**.  

**Supporting Evidence:**  
- **Trajectory H03:** Clicking **G (g1)** changes G from 1 → 0. Neighbors (F, H, D) remain unchanged.  
- **Trajectory H11:** Clicking **F (g1)** changes F from 1 → 0. Neighbors (E, G, C) remain unchanged.  

**Application Procedure:**  
1. Click a cell with glyph **g1**.  
2. The clicked cell's value flips.  
3. No other cells are modified.  

---

### **Glyph g2**
**Rule:**  
- When **g2** is clicked, the **clicked cell** flips its value (0 → 1 or 1 → 0).  
- **Neighbors** are **unchanged**.  

**Supporting Evidence:**  
- **Trajectory H02:** Clicking **E (g2)** changes E from 0 → 1. Neighbors (B, D, F, H) remain unchanged.  
- **Trajectory H05:** Clicking **F (g1)** (not g2) changes F from 1 → 0. Neighbors (E, G, C) remain unchanged.  

**Application Procedure:**  
1. Click a cell with glyph **g2**.  
2. The clicked cell's value flips.  
3. No other cells are modified.  

---

### **Glyph g3**
**Rule:**  
- When **g3** is clicked, the **clicked cell** flips its value (0 → 1 or 1 → 0).  
- **Neighbors** are **unchanged**.  

**Supporting Evidence:**  
- **Trajectory H01:** Clicking **I (g3)** changes I from 0 → 1. Neighbor H remains 1.  
- **Trajectory H13:** Clicking **A (g3)** changes A from 1 → 0. Neighbor B remains 0.  

**Application Procedure:**  
1. Click a cell with glyph **g3**.  
2. The clicked cell's value flips.  
3. No other cells are modified.  

---

### **Unresolved Cases**  
- **Neighbor Effects:** No trajectory shows changes to neighboring cells, suggesting that the neighbor_table is not used.  
- **Boundary Behavior:** All corner cells (e.g., A, I) and edge cells (e.g., B, H) are unaffected by neighbors, consistent with the "self" stencil.  

**Conclusion:**  
The rules are consistent across all glyphs, with the only effect being the flipped value of the clicked cell. No neighbor modifications are observed in any trajectory.