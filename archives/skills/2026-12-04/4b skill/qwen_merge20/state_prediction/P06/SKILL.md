

# State-Transition Rules for Glyphs g1, g2, and g3 (Instance P06)

## Application Procedure

To predict the board after a click, follow these steps:

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the corresponding rule** based on the glyph and value:  
   - **g1**:  
     - If the cell is **1**, toggle itself, the cell to the **right**, and the cell **below** (if within bounds).  
     - If the cell is **0**, toggle itself, the cell to the **right**, and the cell **above** (if within bounds).  
   - **g2**:  
     - If the cell is **1**, toggle itself, the cell to the **left**, and the cell **above** (if within bounds).  
     - If the cell is **0**, toggle itself, the cell to the **right**, and the cell **below** (if within bounds).  
   - **g3**:  
     - Toggle the cell itself **only**.  
4. **Apply all changes simultaneously** using the original board state before the click.  
5. **Clip at boundaries**: Ignore non-existent neighbors (e.g., no "above" for top-row cells).  

---

## Conditional Rules

### **Glyph g1**
- **When clicked and value is 1**:  
  - Toggle the cell itself, the cell to the **right**, and the cell **below** (if within bounds).  
  - **Example**: Clicking **E (1)** toggles **E**, **F (right)**, and **H (below)**.  
- **When clicked and value is 0**:  
  - Toggle the cell itself, the cell to the **right**, and the cell **above** (if within bounds).  
  - **Example**: Clicking **G (0)** toggles **G**, **H (right)**, and **E (above)**.  

**Unresolved Cases**:  
- If the cell is at the **rightmost column**, the "right" neighbor is ignored.  
- If the cell is at the **bottom row**, the "below" neighbor is ignored.  

---

### **Glyph g2**
- **When clicked and value is 1**:  
  - Toggle the cell itself, the cell to the **left**, and the cell **above** (if within bounds).  
  - **Example**: Clicking **H (1)** toggles **H**, **G (left)**, and **E (above)**.  
- **When clicked and value is 0**:  
  - Toggle the cell itself, the cell to the **right**, and the cell **below** (if within bounds).  
  - **Example**: Clicking **C (0)** toggles **C**, **D (right)**, and **E (below)**.  

**Unresolved Cases**:  
- If the cell is at the **leftmost column**, the "left" neighbor is ignored.  
- If the cell is at the **top row**, the "above" neighbor is ignored.  

---

### **Glyph g3**
- **Always toggle the cell itself** (0 → 1 or 1 → 0).  
- **No adjacent cells are affected**.  
- **Example**: Clicking **B (1)** toggles **B** to 0.  

**Unresolved Cases**:  
- Some sources suggest g3 may toggle cells two rows below when 0 (e.g., H16), but this is inconsistent with the majority of evidence and may be an edge case.  

---

## Notes on Conflicts and Ambiguities

- **g1 and g2**: Rules for toggling adjacent cells are consistent across most sources, but edge cases (e.g., corner cells) require boundary checks.  
- **g3**: Most sources confirm it toggles only the clicked cell, but H16 suggests an exception for 0-value cells. This rule is applied as per majority evidence.  
- **Boundary Behavior**: All rules assume non-existent neighbors are ignored.  

---

## Example Application

**Initial State**:  
```
A(g2,1) B(g3,1) C(g1,1)  
D(g3,1) E(g1,1) F(g3,0)  
G(g1,0) H(g2,0) I(g1,1)
```

**Clicking E (g1, 1)**:  
- Toggle E → 0, F (right) → 0, H (below) → 1.  
**New State**:  
```
A(g2,1) B(g3,1) C(g1,1)  
D(g3,1) E(g1,0) F(g3,0)  
G(g1,0) H(g2,0) I(g1,1)
```

---

## Unresolved Cases

- **g1**: The rule for 0-value cells toggling "above" is supported by H01, H02, H03, H07, H10, H12, H19, H20.  
- **g2**: The rule for 1-value cells toggling "above" is supported by H10, H19, H20.  
- **g3**: The rule for toggling only the cell itself is supported by H01–H09, H10–H15, H17–H20. H16's rule for 0-value cells is considered an exception but not applied here.  

This skill synthesizes the most consistent rules from the provided sources, with unresolved cases noted for further validation.