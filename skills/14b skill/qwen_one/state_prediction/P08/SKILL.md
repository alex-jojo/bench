

### Reusable Skill for Instance P08

#### Glyph g1 (Buttons B, E, I)
**Rule:**  
When a cell with glyph g1 is clicked:
- If the cell was **0** before the click, it toggles **itself** and the **cell directly below** (if it exists).  
- If the cell was **1** before the click, it toggles **itself** and the **cell directly to the right** (if it exists).  

**Supporting Evidence:**
- **H01 Step 2:** Clicking E (g1, value 1) toggled E (position 4) and G (position 6, directly below E in row 3, column 1).  
- **H09 Step 1:** Clicking B (g1, value 0) toggled B (position 1) and E (position 4, directly below B).  
- **H10 Step 1:** Clicking E (g1, value 0) toggled E (position 4) and F (position 5, directly to the right of E).  

**Unresolved Cases:**  
- Inconsistent toggling of diagonally adjacent cells (e.g., H01) and lack of clear boundary behavior for right/down neighbors.  

---

#### Glyph g2 (Buttons C, D, G)
**Rule:**  
When a cell with glyph g2 is clicked, it **toggles only itself** (0 ↔ 1).  

**Supporting Evidence:**
- **H01 Step 1:** Clicking G (g2, value 1) toggled G (position 6) from 1 to 0.  
- **H02 Step 1:** Clicking C (g2, value 1) toggled C (position 2) from 1 to 0.  
- **H05 Step 1:** Clicking C (g2, value 0) toggled C (position 2) from 0 to 1.  

**Unresolved Cases:**  
- No observed changes to neighboring cells, but boundary behavior (e.g., edge cells) not tested.  

---

#### Glyph g3 (Buttons A, F, H)
**Rule:**  
When a cell with glyph g3 is clicked, it **toggles only itself** (0 ↔ 1).  

**Supporting Evidence:**
- **H01 Step 1:** Clicking G (g2, not g3) did not apply.  
- **H03 Step 1:** Clicking F (g3, value 1) toggled F (position 5) from 1 to 0.  
- **H07 Step 1:** Clicking A (g3, value 1) toggled A (position 0) from 1 to 0.  
- **H09 Step 4:** Clicking H (g3, value 0) toggled H (position 7) from 0 to 1.  

**Unresolved Cases:**  
- No observed changes to neighboring cells, but boundary behavior (e.g., edge cells) not tested.  

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the value** of the clicked cell (0 or 1) before the click.  
3. **Apply the rule** for the glyph:  
   - **g1:** Toggle the cell and the specified neighbor (below for 0, right for 1).  
   - **g2/g3:** Toggle only the cell itself.  
4. **Clip changes at board boundaries** (e.g., no neighbor for edge cells).  
5. **Apply changes simultaneously** using the original board state.  

**Note:** For g1, the neighbor toggled depends on the cell's value before the click. This rule is inferred from partial evidence and may require further validation.