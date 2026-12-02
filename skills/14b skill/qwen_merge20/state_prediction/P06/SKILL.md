

# Synthesized Skill for Instance P06

## **Glyph Transition Rules**  
All rules apply **simultaneously** using the **original board state** before the click. Changes are **clipped at board boundaries** (no out-of-bounds modifications). Chained clicks are **not triggered**.

---

### **Glyph g1 (Buttons E, G, I)**  
**Rule**:  
- **If the clicked g1 cell is `1`**: Toggle **itself** and the **cell to the right** (if in bounds).  
- **If the clicked g1 cell is `0`**: Toggle **itself**, the **cell to the right** (if in bounds), and the **cell directly below** (if in bounds).  

**Evidence**:  
- Clicking **E (g1, 1)** toggled E, F (right), and H (below).  
- Clicking **G (g1, 0)** toggled G, H (right).  
- Clicking **I (g1, 0)** toggled only I (no right/below neighbors).  

**Unresolved Cases**:  
- No observed behavior for g1 when clicked on `1` and the **right or below neighbor is out of bounds** (e.g., column 3 or row 3).  

---

### **Glyph g2 (Buttons A, C, H)**  
**Rule**:  
- **If the clicked g2 cell is `1`**: Toggle **itself**, the **cell above** (if in bounds), and the **cell to the left** (if in bounds).  
- **If the clicked g2 cell is `0`**: Toggle **itself**, the **cell above** (if in bounds), and the **cell to the left** (if in bounds).  

**Evidence**:  
- Clicking **H (g2, 1)** toggled H, E (above), and G (left).  
- Clicking **C (g2, 1)** toggled C, B (left).  
- Clicking **A (g2, 0)** toggled only A (no left/above neighbors).  

**Unresolved Cases**:  
- No observed behavior for g2 when clicked on `0` in edge positions (e.g., row 1 or column 1).  

---

### **Glyph g3 (Buttons B, D, F)**  
**Rule**:  
- **Always toggle the clicked cell itself** (0 ↔ 1), **regardless of its value**.  
- **No neighboring cells are affected**.  

**Evidence**:  
- Clicking **B (g3, 1)** toggled B only.  
- Clicking **F (g3, 0)** toggled F only.  

**Unresolved Cases**:  
- No observed behavior for g3 when clicked on `0` (rule assumes symmetry, but untested).  

---

## **Application Procedure**  
1. **Identify the clicked cell’s glyph** (g1, g2, or g3) and its **value (0 or 1)** before the click.  
2. **Apply the glyph-specific rule** based on the value:  
   - **g1**:  
     - If `1`: Toggle self and right neighbor (if in bounds).  
     - If `0`: Toggle self, right, and below (if in bounds).  
   - **g2**:  
     - Toggle self, above, and left (if in bounds), **regardless of value**.  
   - **g3**:  
     - Toggle self only.  
3. **Clip changes at board boundaries** (e.g., no right neighbor for column 3, no above neighbor for row 1).  
4. **Update the board state** with all changes applied simultaneously.  

---

## **Unresolved Cases**  
- **g1**: Behavior when `1` and right/below neighbors are out of bounds.  
- **g2**: Behavior for `0` in edge positions (e.g., row 1 or column 1).  
- **g3**: Behavior when clicked on `0` (assumed to toggle self only, but untested).  

**Note**: Rules are derived from multiple trajectories but may require refinement with additional data.