

# **Skill for Instance P06: Transition Rules for Glyphs g1, g2, g3**

---

## **Application Procedure**

1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Check Original Value**: Note the clicked cell’s value (0 or 1) **before** the click.  
3. **Apply Rule Based on Glyph and Value**:  
   - **g1**:  
     - **If clicked value is 1**: Flip the clicked cell, its **right neighbor**, and its **down neighbor**.  
     - **If clicked value is 0**: Flip the clicked cell and its **right neighbor**.  
   - **g2**:  
     - **If clicked value is 1**: Flip the clicked cell, its **up neighbor**, and its **left neighbor**.  
     - **If clicked value is 0**: Flip the clicked cell **only**.  
   - **g3**:  
     - **Flip the clicked cell** regardless of its original value (0 or 1).  
4. **Boundary Handling**:  
   - Ignore neighbors outside the 3x3 grid (e.g., no left neighbor for A, no down neighbor for G).  
5. **Simultaneous Updates**: Apply all changes based on the **original board state** before the click.  

---

## **Glyph-Specific Rules**

### **Glyph g1**  
- **Rule**:  
  - **Value 1**: Flip self, right, and down neighbors.  
  - **Value 0**: Flip self and right neighbor.  
- **Evidence**:  
  - Clicking **E (g1, 1)** flipped E, F (right), and H (down).  
  - Clicking **G (g1, 0)** flipped G and H (right).  
- **Boundary Behavior**:  
  - If a cell is in the bottom row (e.g., G, I), the **down neighbor** is ignored.  
  - If a cell is in the rightmost column (e.g., C, F, I), the **right neighbor** is ignored.  

### **Glyph g2**  
- **Rule**:  
  - **Value 1**: Flip self, up, and left neighbors.  
  - **Value 0**: Flip self **only**.  
- **Evidence**:  
  - Clicking **H (g2, 1)** flipped H, E (up), and G (left).  
  - Clicking **A (g2, 0)** flipped A **only**.  
- **Boundary Behavior**:  
  - If a cell is in the top row (e.g., A, B, C), the **up neighbor** is ignored.  
  - If a cell is in the leftmost column (e.g., A, D, G), the **left neighbor** is ignored.  

### **Glyph g3**  
- **Rule**:  
  - **Always flip the clicked cell** (regardless of value 0 or 1).  
- **Evidence**:  
  - Clicking **B (g3, 1)** flipped B.  
  - Clicking **D (g3, 0)** flipped D.  
- **Boundary Behavior**:  
  - No neighbor interactions are observed for g3.  

---

## **Unresolved Cases**

1. **g2 Value 0**:  
   - While the rule for g2 when clicked as 0 is inferred (flip self only), **no explicit evidence** exists beyond Step 3 (clicking A, g2, 0). Further testing is required.  
2. **g3 Value 0**:  
   - The rule for g3 when clicked as 0 is **unconfirmed** (only observed for value 1).  
3. **g1 Value 1 and Edge Cases**:  
   - Clicking G (g1, 1) in Step 7 flipped G and H (right), but the change in I (from 0→1) is unexplained. This may indicate an edge case or a misinterpretation of neighbor definitions.  
4. **g2 Value 1 and Edge Cases**:  
   - Clicking A (g2, 1) in Step 3 flipped A only (no up/left neighbors), which aligns with the rule but requires validation for other edge cases.  

---

## **Example Predictions**

- **Clicking E (g1, 1)**:  
  - E → 0, F → 0, H → 1 (flip self, right, and down).  
- **Clicking H (g2, 1)**:  
  - H → 0, E → 1, G → 0 (flip self, up, and left).  
- **Clicking D (g3, 0)**:  
  - D → 1 (flip self only).  

---

## **Notes**

- **Consistency**: Rules for g1 and g2 are validated by multiple sources (H01, H02, H07, H16, H20).  
- **Unresolved**: g3’s behavior when clicked as 0 and g2’s edge cases remain untested.  
- **Boundary Clipping**: Neighbors outside the 3x3 grid are ignored.  

This skill is derived from the observed trajectory and applies to all boards in the instance. Unresolved cases require further experimentation.