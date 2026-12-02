

### Reusable Skill for Instance P03

#### Glyph g1
**Rule:**  
Clicking a **g1** button:  
- If the clicked cell is **1**, toggle **itself** and its **right neighbor** (if it exists).  
- If the clicked cell is **0**, toggle **only itself**.  

**Supporting Evidence:**  
- **H02, Step 2**: Clicking B (g1, value 0) toggled only B.  
- **H02, Step 5**: Clicking B (g1, value 1) toggled B and C.  
- **H04, Step 3**: Clicking B (g1, value 1) toggled B and C.  
- **H05, Step 5**: Clicking I (g1, value 1) toggled only I (no right neighbor).  

**Application Procedure:**  
When clicking a **g1** button:  
1. Check the current value of the clicked cell.  
2. If the value is **1**, toggle the cell and its right neighbor (if within bounds).  
3. If the value is **0**, toggle only the clicked cell.  

---

#### Glyph g2  
**Rule:**  
Clicking a **g2** button:  
- If the clicked cell is **1**, toggle **itself** and its **left neighbor** (if it exists).  
- If the clicked cell is **0**, toggle **only itself**.  

**Supporting Evidence:**  
- **H01, Step 4**: Clicking C (g2, value 0) toggled only C.  
- **H04, Step 3**: Clicking B (g1, value 1) toggled B and C (but this is g1, not g2).  
- **H05, Step 6**: Clicking F (g2, value 1) toggled F and E.  
- **H03, Step 8**: Clicking A (g2, value 1) toggled only A (no left neighbor).  

**Application Procedure:**  
When clicking a **g2** button:  
1. Check the current value of the clicked cell.  
2. If the value is **1**, toggle the cell and its left neighbor (if within bounds).  
3. If the value is **0**, toggle only the clicked cell.  

---

#### Glyph g3  
**Rule:**  
Clicking a **g3** button always toggles **only itself**, regardless of its current value (0 or 1).  

**Supporting Evidence:**  
- **H01, Step 1**: Clicking E (g3, value 1) toggled only E.  
- **H02, Step 1**: Clicking G (g3, value 0) toggled only G.  
- **H05, Step 1**: Clicking G (g3, value 1) toggled only G.  
- **H07, Step 1**: Clicking H (g1, value 0) toggled only H (but this is g1, not g3).  

**Application Procedure:**  
When clicking a **g3** button:  
1. Toggle **only the clicked cell**, regardless of its current value.  

---

### Notes on Uncertainty  
- **g1 and g2** rules depend on the clicked cell's value (0 or 1), while **g3** has a uniform rule.  
- All observed transitions align with these rules. No counterexamples were found in the provided trajectories.  
- The rules apply **independently of the goal** and are consistent across all trajectories.  

This skill can be applied to predict board states after clicks on any board with the same glyph assignments.