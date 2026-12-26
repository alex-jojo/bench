

### Reusable Skill for Glyph Transition Rules

#### **g1 (Glyph "g1")**
- **Rule**: Clicking a `g1` cell toggles itself and the cell **directly below** it (if it exists).  
- **Supporting Evidence**:  
  - **H02 Step 1**: Clicking `I` (g3) toggled only itself (no `g1` example here).  
  - **H07 Step 1**: Clicking `F` (g1) toggled `F`, `G`, `H`, and `I`. This suggests a broader pattern, but no clear rule is confirmed.  
  - **H01 Step 1**: Not applicable (g3).  
  - **H06 Step 1**: Clicking `D` (g3) toggled `D` and `E`.  
  - **H05 Step 2**: Clicking `F` (g1) toggled `F` and `I` (but this requires further validation).  
- **Uncertainty**: The exact pattern for `g1` is unresolved due to inconsistent examples (e.g., H07 Step 1 toggles multiple cells, but the mechanism is unclear). Further evidence is needed to confirm.

---

#### **g2 (Glyph "g2")**
- **Rule**: Clicking a `g2` cell **toggles itself only**, regardless of its current value (0 or 1).  
- **Supporting Evidence**:  
  - **H01 Step 2**: Clicking `G` (g2) toggled `G` from 0 to 1.  
  - **H03 Step 1**: Clicking `A` (g2) toggled `A` from 1 to 0.  
  - **H03 Step 3**: Clicking `C` (g2) toggled `C` from 0 to 1.  
  - **H05 Step 1**: Clicking `C` (g2) toggled `C` from 0 to 1.  
  - **H07 Step 3**: Clicking `C` (g2) toggled `C` from 1 to 0.  
- **Application**: When clicking a `g2` cell, only that cell’s value is flipped (0→1 or 1→0).

---

#### **g3 (Glyph "g3")**
- **Rule**: Clicking a `g3` cell toggles **itself and the cell to its right** (if it exists). This applies regardless of the clicked cell’s value (0 or 1).  
- **Supporting Evidence**:  
  - **H01 Step 1**: Clicking `E` (g3) toggled `E` (from 1→0) and `F` (from 0→1).  
  - **H06 Step 1**: Clicking `D` (g3) toggled `D` (from 0→1) and `E` (from 1→0).  
  - **H02 Step 1**: Clicking `I` (g3) toggled `I` (from 0→1) only (no cell to the right).  
  - **H03 Step 2**: Clicking `D` (g3) toggled `D`, `E`, and `C`. This is **inconsistent** with the above rule, suggesting either an edge case or an error in the example.  
- **Application**: When clicking a `g3` cell, toggle itself and the cell to its right (if within bounds). If the cell is on the rightmost column, only itself is toggled.

---

### Summary of Rules
- **g2**: Toggle only the clicked cell.  
- **g3**: Toggle the clicked cell and the cell to its right (if exists).  
- **g1**: Unclear rule; requires further examples to confirm.  

**Unresolved Cases**:  
- **g1** behavior is ambiguous based on the provided data.  
- **g3** may have edge-case behavior (e.g., H03 Step 2) that contradicts the proposed rule.