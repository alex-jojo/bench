

# Skill for P05: Board Transition Rules for Glyphs g1, g2, and g3

## **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Check Value**: Note the original value (0 or 1) of the clicked cell before the click.  
3. **Apply Glyph-Specific Rule**:  
   - **g1**: Flip the cell and its **down neighbor** (if exists).  
   - **g2**: Flip the cell **only**.  
   - **g3**:  
     - If the cell is **1**, flip the cell and its **right neighbor** (if exists).  
     - If the cell is **0**, flip the cell **only**.  
4. **Boundary Handling**:  
   - If a neighbor is out of bounds (e.g., bottom row for g1, rightmost column for g3), ignore it.  
5. **Simultaneous Updates**: Apply all changes using the **original board state** before the click.  

---

## **Conditional Rules**

### **Glyph g1**  
- **Rule**: Clicking a g1 cell flips the cell **and its down neighbor** (if within bounds).  
- **Evidence**:  
  - Clicking **F (g1, 1)** flipped **F** (1→0) and **I** (1→0).  
  - Clicking **B (g1, 1)** flipped **B** (1→0) and **E** (0→1).  
- **Boundary Case**: If the cell is in the bottom row (e.g., **I**), only the clicked cell is flipped.  

### **Glyph g2**  
- **Rule**: Clicking a g2 cell **flips the cell only**.  
- **Evidence**:  
  - Clicking **A (g2, 1)** flipped **A** (1→0).  
  - Clicking **C (g2, 1)** flipped **C** (1→0).  
- **Boundary Case**: No neighbor interactions observed; rule applies universally.  

### **Glyph g3**  
- **Rule**:  
  - If the cell is **1**, flip the cell and its **right neighbor** (if within bounds).  
  - If the cell is **0**, flip the cell **only**.  
- **Evidence**:  
  - Clicking **D (g3, 1)** flipped **D** (1→0) and **E** (1→0).  
  - Clicking **I (g3, 0)** flipped **I** (0→1) (no right neighbor).  
- **Boundary Case**: If the cell is in the rightmost column (e.g., **I**), only the clicked cell is flipped.  

---

## **Unresolved Cases**  
1. **g1 Behavior on 0 Value**:  
   - No evidence for how g1 behaves when clicked on a 0 cell (e.g., clicking **H (g1, 0)**).  
   - Step 4 in H01 suggests **H** flipped from 0→1, but no neighbor changes.  

2. **g3 Behavior on 0 Value**:  
   - Clicking a g3 cell with value 0 (e.g., **I**) flips only the cell (no neighbor changes).  
   - No evidence for interactions with other neighbors (e.g., left, up, down).  

3. **Neighbor Interactions for g1/g3**:  
   - Some sources suggest g1 might affect left/right neighbors (e.g., H08), but this is not confirmed in the trajectory.  
   - g3’s rule assumes only right neighbor interaction, but no evidence for other directions.  

4. **Boundary Conditions**:  
   - For g1 in the bottom row (e.g., **I**) or g3 in the rightmost column (e.g., **I**), only the clicked cell is flipped.  
   - No data confirms how edge cases (e.g., g1 in row 2, column 3) are handled.  

---

## **Notes**  
- **Consistency**: Rules for g1, g2, and g3 are derived from observed steps in the trajectory (e.g., H01, H04, H11).  
- **Terminal Reward**: The final state matches the goal, validating the rules’ consistency.  
- **Chained Effects**: No chained clicks or intermediate rewards are considered; all changes are applied simultaneously.  

This skill applies to all boards in the instance, assuming the rules are consistent across configurations. Edge cases and neighbor interactions require further experimentation.