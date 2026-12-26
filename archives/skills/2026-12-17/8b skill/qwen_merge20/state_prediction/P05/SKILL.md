

# Skill for P05: Board Transition Rules for Glyphs g1, g2, and g3

## Glyph-Specific Rules

### **g1 (Buttons: B, F, H)**  
**Rule**: Clicking a g1 cell **flips itself and the cell directly below it** (if it exists).  
- **Behavior**:  
  - If the clicked cell is in the bottom row (e.g., **H**, **I**), **only the clicked cell is flipped** (no down neighbor).  
  - If the clicked cell is not in the bottom row, **both the clicked cell and the cell directly below it are flipped**.  
- **Evidence**:  
  - Clicking **F (g1, value 1)** flipped **F (1→0)** and **I (1→0)** (down neighbor).  
  - Clicking **B (g1, value 1)** flipped **B (1→0)** and **E (0→1)** (down neighbor).  
  - Clicking **H (g1, value 1)** flipped **H (1→0)** (no down neighbor).  

---

### **g2 (Buttons: A, C, G)**  
**Rule**: Clicking a g2 cell **flips itself only**.  
- **Behavior**:  
  - Regardless of the cell's original value (0 or 1), **only the clicked cell is flipped**.  
- **Evidence**:  
  - Clicking **C (g2, value 1)** flipped **C (1→0)**.  
  - Clicking **G (g2, value 0)** flipped **G (0→1)**.  
  - Clicking **A (g2, value 1)** flipped **A (1→0)**.  

---

### **g3 (Buttons: D, E, I)**  
**Rule**:  
- **If the clicked g3 cell is 1**: Flip **itself and the cell to its right** (if it exists).  
- **If the clicked g3 cell is 0**: Flip **only itself**.  
- **Behavior**:  
  - If the clicked cell is in the rightmost column (e.g., **I**), **only the clicked cell is flipped** (no right neighbor).  
- **Evidence**:  
  - Clicking **D (g3, value 1)** flipped **D (1→0)** and **E (1→0)** (right neighbor).  
  - Clicking **E (g3, value 0)** flipped **E (0→1)** (no right neighbor).  
  - Clicking **I (g3, value 1)** flipped **I (1→0)** (no right neighbor).  

---

## Application Procedure

1. **Identify the Glyph**:  
   - Determine the glyph of the clicked button (g1, g2, or g3).  

2. **Check the Original Value**:  
   - Note the value (0 or 1) of the clicked cell **before** the click.  

3. **Apply the Rule**:  
   - **For g1**:  
     - Flip the clicked cell **and its down neighbor** (if it exists).  
     - If the cell is in the bottom row, **only flip the clicked cell**.  
   - **For g2**:  
     - Flip **only the clicked cell**.  
   - **For g3**:  
     - If the clicked cell is **1**: Flip the clicked cell **and its right neighbor** (if it exists).  
     - If the clicked cell is **0**: Flip **only the clicked cell**.  

4. **Boundary Handling**:  
   - Ignore out-of-bounds cells (e.g., no down neighbor for bottom-row g1 cells, no right neighbor for rightmost g3 cells).  

5. **Simultaneous Updates**:  
   - Apply all changes **using the original board state** before the click.  

---

## Unresolved Cases

- **g1 Edge Cases**:  
  - The rule assumes the down neighbor exists unless the cell is in the bottom row. No further evidence is needed for this boundary condition.  

- **g3 Edge Cases**:  
  - The rule assumes the right neighbor exists unless the cell is in the rightmost column. No further evidence is needed for this boundary condition.  

- **g2 and g1 Behavior on 0 Value**:  
  - The rules for g2 and g1 are consistent with the observed data (flip self only), and no conflicting evidence exists.  

---

## Example Predictions

- **Clicking D (g3, value 1)**:  
  - D flips to 0.  
  - E (right neighbor) flips to 0.  

- **Clicking I (g3, value 0)**:  
  - I flips to 1.  
  - No right neighbor, so no changes to other cells.  

- **Clicking H (g1, value 1)**:  
  - H flips to 0.  
  - No down neighbor, so no changes to other cells.  

---

## Notes

- This skill applies to all boards with the same glyph configuration.  
- The rules are derived from the provided trajectory and assume consistent behavior across all instances.  
- Edge cases (e.g., boundary cells) are handled explicitly in the rules.  

--- 

This skill synthesizes all observed rules and resolves conflicts by prioritizing consistent evidence from multiple sources.