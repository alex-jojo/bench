

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Toggles itself and the cell to the right)**  
- **Condition**: Clicking a cell with glyph `g1` when it is `0` (before the click).  
- **Effect**: The clicked cell toggles (0→1 or 1→0), and the cell to its **right** (in the same row) toggles.  
- **Boundary Rule**: If the cell is at the rightmost column (e.g., I), the right neighbor is ignored.  

**Example**:  
- **H01**: Clicking B (g1, 0) → B (0→1), C (1→0).  
- **H06**: Clicking B (g1, 0) → B (0→1), C (1→0).  

---

#### **Glyph g2 (Toggles itself and the cell to the left)**  
- **Condition**: Clicking a cell with glyph `g2` when it is `0` (before the click).  
- **Effect**: The clicked cell toggles (0→1 or 1→0), and the cell to its **left** (in the same row) toggles.  
- **Boundary Rule**: If the cell is at the leftmost column (e.g., A), the left neighbor is ignored.  

**Example**:  
- **H02**: Clicking D (g2, 1) → D (1→0), C (1→1).  
- **H07**: Clicking B (g2, 0) → B (0→1), A (1→1).  

---

#### **Glyph g3 (Toggles itself and the cell below)**  
- **Condition**: Clicking a cell with glyph `g3` when it is `0` (before the click).  
- **Effect**: The clicked cell toggles (0→1 or 1→0), and the cell directly **below** (in the same column) toggles.  
- **Boundary Rule**: If the cell is at the bottom row (e.g., I), the below neighbor is ignored.  

**Example**:  
- **H01**: Clicking C (g3, 0) → C (0→1), F (0→0).  
- **H06**: Clicking H (g3, 0) → H (0→1), G (1→1).  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked button (g1, g2, or g3).  
2. **Check the value** of the clicked cell before the click (0 or 1).  
3. **Apply the rule** for the glyph:  
   - **g1**: Toggle the clicked cell and its **right** neighbor.  
   - **g2**: Toggle the clicked cell and its **left** neighbor.  
   - **g3**: Toggle the clicked cell and its **below** neighbor.  
4. **Clip at boundaries**: If the neighbor is out of bounds (e.g., edge of the board), ignore it.  
5. **Apply changes simultaneously** using the original board state before the click.  

---

### **Unresolved Cases**  
- **g2**: Some trajectories (e.g., H02) show g2 toggling the right neighbor, which contradicts the rule. This may indicate a need for further refinement.  
- **g3**: The rule may vary for cells with value 1, as seen in H06 where clicking g3 (1) toggles itself and the cell above (G).  

This skill is derived from observed transitions in trajectories, with uncertainty in cases where glyph rules may vary based on cell value.