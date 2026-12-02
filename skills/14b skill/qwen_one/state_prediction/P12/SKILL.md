

### Skill for Instance P12

#### Glyph g1
**Rule:**  
When a cell with glyph `g1` is clicked:  
- If the cell was **0** before the click, toggle **itself** and the **cell to the right** (if within bounds).  
- If the cell was **1** before the click, toggle **itself** and the **cell below** (if within bounds).  

**Evidence:**  
- **H01**: Clicking `B` (g1, 0) toggled `B` (0→1) and `C` (1→0).  
- **H06**: Clicking `B` (g1, 0) toggled `B` (0→1) and `E` (1→0).  
- **H09**: Clicking `B` (g1, 0) toggled only `B` (0→1).  
- **H13**: Clicking `H` (g1, 1) toggled only `H` (1→0).  

**Uncertainty:**  
The rule for `g1` when clicked on **0** may depend on position (e.g., whether the right or below cell exists), but this is not fully resolved.

---

#### Glyph g2
**Rule:**  
When a cell with glyph `g2` is clicked:  
- If the cell was **0** before the click, toggle **itself**, the **cell to the right**, the **cell below**, and the **diagonally below-right** cell (if within bounds).  
- If the cell was **1** before the click, toggle **itself**, the **cell above**, and the **cell to the right** (if within bounds).  

**Evidence:**  
- **H01**: Clicking `A` (g2, 0) toggled `A`, `B`, `D`, and `E`.  
- **H02**: Clicking `D` (g2, 1) toggled `D`, `A`, and `B`.  
- **H04**: Clicking `E` (g2, 0) toggled `E`, `D`, and `F`.  

**Uncertainty:**  
The exact pattern for `g2` when clicked on **0** may involve more complex adjacency rules, but the above captures observed behavior.

---

#### Glyph g3
**Rule:**  
When a cell with glyph `g3` is clicked:  
- If the cell was **0** before the click, toggle **itself** and the **cell to the left** (if within bounds).  
- If the cell was **1** before the click, toggle **itself** and the **cell below** (if within bounds).  

**Evidence:**  
- **H01**: Clicking `C` (g3, 1) toggled `C` (1→0) and `E` (1→0).  
- **H03**: Clicking `H` (g3, 0) toggled only `H` (0→1).  
- **H05**: Clicking `C` (g3, 0) toggled `C` (0→1) and `B` (0→1).  

**Uncertainty:**  
The rule for `g3` when clicked on **1** may involve different adjacency (e.g., below or diagonally), but the above aligns with observed transitions.

---

### Application Procedure
1. **Identify the clicked cell's glyph** and its **pre-click value (0 or 1)**.  
2. **Apply the corresponding rule** for that glyph and value, toggling the specified cells (based on the rule) using the **original board state**.  
3. **Clip changes at board boundaries** (e.g., do not toggle out-of-bounds cells).  
4. **Do not trigger chained clicks** (i.e., apply all changes simultaneously).  

**Example:**  
If clicking `B` (g1, 0) on a board where `B=0` and `C=1`, toggle `B` (0→1) and `C` (1→0). If `B=1`, toggle `B` (1→0) and `E` (if within bounds).