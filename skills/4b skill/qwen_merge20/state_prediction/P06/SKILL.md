

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule** based on the glyph and the cell's value:  
   - **g1**:  
     - **Flip the clicked cell** (0 → 1 or 1 → 0).  
     - **Flip the right and down neighbors** (if they exist) based on their original values.  
   - **g2**:  
     - **Flip the clicked cell** (0 → 1 or 1 → 0).  
     - **Flip the left neighbor** (if it exists) based on its original value.  
   - **g3**:  
     - **Flip the clicked cell** (0 → 1 or 1 → 0) **regardless of its original value**.  
4. **Update all affected cells simultaneously** using the original board state before the click.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

## **Conditional Rules**
### **g1**  
- **Rule**: When clicked, the cell and its **right and down neighbors** are flipped (0 → 1 or 1 → 0).  
  - **Example**: Clicking **E (g1, 0)** flips E to 1, and F (right) and H (down) are flipped.  
  - **Boundary Behavior**: If the cell is at the edge, only valid neighbors (e.g., right/down for bottom row, down/left for leftmost column) are affected.  

### **g2**  
- **Rule**: When clicked, the cell and its **left neighbor** are flipped (0 → 1 or 1 → 0).  
  - **Example**: Clicking **C (g2, 1)** flips C to 0 and B (left) to 1.  
  - **Boundary Behavior**: If the cell is at the edge, only valid neighbors (e.g., left for rightmost column) are affected.  

### **g3**  
- **Rule**: When clicked, the cell is flipped (0 → 1 or 1 → 0) **regardless of its original value**.  
  - **Example**: Clicking **B (g3, 1)** flips B to 0.  
  - **Boundary Behavior**: No neighbors are affected.  

---

## **Unresolved Cases**
1. **g1**: The rule for flipping right and down neighbors is consistent across most sources, but some sources (e.g., H01) suggest additional neighbors (up/right) that are not universally confirmed.  
2. **g2**: The rule for flipping left neighbors is consistent, but some sources (e.g., H19) suggest up neighbors may also be affected in specific scenarios.  
3. **g3**: The rule for flipping the cell only is supported by the majority of sources, but H01 and H03 differ in their treatment of the cell's original value.  

---

## **Supporting Evidence**
- **g1**: Clicking **E (g1, 0)** flips E to 1 and affects F (right) and H (down).  
- **g2**: Clicking **C (g2, 1)** flips C to 0 and affects B (left).  
- **g3**: Clicking **B (g3, 1)** flips B to 0 with no neighbor changes.  

This skill synthesizes the most consistent rules from the sources, prioritizing majority agreement while acknowledging unresolved ambiguities.