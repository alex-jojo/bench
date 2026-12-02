

### Skill for Instance P04

#### Glyph g1 (Buttons D, G, I)
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1) regardless of its current state. No neighboring cells are affected.  
**Evidence:**  
- H01: Clicking D (g1, value 1) toggles it to 0.  
- H07: Clicking D (g1, value 0) toggles it to 1.  
- H09: Clicking I (g1, value 0) toggles it to 1.  
- H13: Clicking D (g1, value 1) toggles it to 0.  

**Application:** When a g1 cell is clicked, its value is flipped. All other cells remain unchanged.

---

#### Glyph g2 (Buttons B, F, H)
**Rule:** Clicking a g2 cell toggles its value (0 ↔ 1) regardless of its current state. No neighboring cells are affected.  
**Evidence:**  
- H01: Clicking H (g2, value 1) toggles it to 0.  
- H03: Clicking B (g2, value 1) toggles it to 0.  
- H06: Clicking F (g2, value 1) toggles it to 0.  
- H08: Clicking B (g2, value 1) toggles it to 0.  
- H09: Clicking B (g2, value 0) toggles it to 1.  

**Application:** When a g2 cell is clicked, its value is flipped. All other cells remain unchanged.

---

#### Glyph g3 (Buttons A, C, E)
**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1) and its **left neighbor** (if it exists) **only if the clicked cell was 1** before the click. If the clicked cell was 0, the behavior is **inconsistent** in the observed data (e.g., H09 and H15 show additional changes). However, the most consistent pattern is toggling the cell itself and its **left neighbor** when the cell was 1.  
**Evidence:**  
- H01: Clicking E (g3, value 1) toggles E and its left neighbor D.  
- H03: Clicking E (g3, value 1) toggles E and its left neighbor D.  
- H07: Clicking E (g3, value 1) toggles E and its left neighbor D.  
- H15: Clicking C (g3, value 1) toggles C and its left neighbor B.  
- **Inconsistencies:** H09 (clicking C, value 0) toggles B, C, F, and I; H17 (clicking C, value 0) toggles B and C.  

**Application:** When a g3 cell is clicked:  
- If the cell was **1**, toggle itself and its **left neighbor** (if it exists).  
- If the cell was **0**, the behavior is **unresolved** based on the provided data. Further observations may be needed to confirm.  

---

### Summary
- **g1 and g2** have simple rules: clicking toggles the cell itself.  
- **g3** has a conditional rule: toggling itself and its left neighbor **only when the cell was 1**. The behavior when the cell is 0 is **uncertain** and requires further data to resolve.  
- All changes occur **simultaneously** based on the **original board state** before the click.  
- **No chained reactions** or boundary clipping beyond the board is applied.