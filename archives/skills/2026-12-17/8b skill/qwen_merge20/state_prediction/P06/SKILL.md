

# **Skill for Instance P06: Board Transition Rules**

---

## **Overview**  
This skill defines the rules for interacting with glyphs `g1`, `g2`, and `g3` on a 3x3 board. The rules are derived from observed transitions in the trajectory and apply simultaneously using the original board state. Neighbors are clipped at boundaries, and no chained clicks are allowed.

---

## **Glyph-Specific Rules**  

### **Glyph g1**  
**Rule**:  
- **If clicked value is 1**: Flip **itself**, its **right**, and **down** neighbors.  
- **If clicked value is 0**: Flip **itself** and its **right** neighbor.  
**Evidence**:  
- Clicking **E (g1, 1)** flipped E, F (right), and H (down).  
- Clicking **G (g1, 0)** flipped G and H (right).  
**Boundary Handling**:  
- For bottom-row cells (e.g., **I**), **down** neighbor is ignored.  
- For rightmost columns (e.g., **C**, **F**, **I**), **right** neighbor is ignored.  

---

### **Glyph g2**  
**Rule**:  
- **If clicked value is 1**: Flip **itself**, its **up**, and **left** neighbors.  
- **If clicked value is 0**: Flip **itself** only.  
**Evidence**:  
- Clicking **H (g2, 1)** flipped H, E (up), and G (left).  
- Clicking **A (g2, 0)** flipped A only.  
**Boundary Handling**:  
- For top-row cells (e.g., **A**, **B**, **C**), **up** neighbor is ignored.  
- For leftmost columns (e.g., **A**, **D**, **G**), **left** neighbor is ignored.  

---

### **Glyph g3**  
**Rule**:  
- **Always**: Flip **itself** regardless of its value (0 or 1).  
**Evidence**:  
- Clicking **B (g3, 1)** flipped B to 0.  
- Clicking **D (g3, 0)** flipped D to 1.  
**Unresolved**:  
- No data exists for g3 when clicked as 0 in the trajectory. The rule assumes flipping itself regardless of value, but this may vary on other boards.  

---

## **Application Procedure**  
1. **Identify Glyph**: Determine the glyph of the clicked cell (e.g., `g1`, `g2`, or `g3`).  
2. **Check Original Value**: Note the cell's value (0 or 1) before the click.  
3. **Apply Rule**:  
   - **g1**:  
     - If value is 1 → flip itself, right, and down neighbors.  
     - If value is 0 → flip itself and right neighbor.  
   - **g2**:  
     - If value is 1 → flip itself, up, and left neighbors.  
     - If value is 0 → flip itself only.  
   - **g3**: Flip itself regardless of value.  
4. **Boundary Handling**:  
   - Ignore out-of-bounds neighbors (e.g., no up for top row, no left for leftmost column).  
5. **Simultaneous Updates**: Apply all changes based on the original board state before the click.  

---

## **Unresolved Cases**  
1. **g3 When Clicked as 0**: No evidence from the trajectory to confirm behavior. The rule assumes flipping itself, but this may not hold for all boards.  
2. **Edge Case Interactions**:  
   - For g1/g2, the rules assume neighbors exist. For example, clicking **A (g2)** affects only valid neighbors (right).  
   - For g1, the rule involving **down** neighbor may vary for edge cells (e.g., **I**).  
3. **Neighbor Definitions**:  
   - For g1, the rule for value 1 includes **down** neighbor, but the observed effect on **I** in Step 7 is ambiguous.  
   - For g2, the rule for value 1 includes **up** and **left** neighbors, but no data confirms this for all cases.  

---

## **Example Predictions**  
- **Clicking E (g1, 1)**: Flip E, F (right), and H (down).  
- **Clicking H (g2, 1)**: Flip H, E (up), and G (left).  
- **Clicking D (g3, 0)**: Flip D to 1.  

---

## **Notes**  
- **Consistency**: Rules for g1 and g2 are validated by the trajectory, while g3's rule is inferred from limited data.  
- **Boundary Conditions**: Neighbors outside the board are ignored, and rules apply to valid cells only.  
- **Simultaneous Updates**: All changes are applied using the original board state, preventing chained effects.  

This skill is derived from the observed trajectory and applies to all boards in the instance. Unresolved cases require further experimentation for validation.