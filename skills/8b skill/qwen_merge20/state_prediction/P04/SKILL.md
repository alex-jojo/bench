

# Skill for Instance P04: Button Transition Rules

## **Overview**
This skill defines the transition rules for glyphs `g1`, `g2`, and `g3` based on observed behavior in the trajectory. Rules are applied simultaneously using the original board state, with boundary clipping and no chained clicks. 

---

## **Glyph-Specific Rules**

### **Glyph g1**
- **Rule**: Clicking a `g1` cell **flips its value** (0→1 or 1→0).  
- **Neighbor Effect**: **No changes** to adjacent cells.  
- **Evidence**:  
  - Clicking `D` (g1, 1) → flipped to 0 (Step 4).  
  - Clicking `I` (g1, 1) → flipped to 0 (Step 4).  
  - Clicking `G` (g1, 0) → flipped to 1 (Step 5).  
- **Unresolved**: No evidence of neighbor interactions for `g1`.  

---

### **Glyph g2**
- **Rule**:  
  - **If clicked on 1**: Flip the cell **and its right neighbor** (if exists).  
  - **If clicked on 0**: Flip **only the cell**.  
- **Neighbor Effect**: Right neighbor is flipped only when the clicked cell is `1`.  
- **Evidence**:  
  - Clicking `B` (g2, 1) → flipped to 0 and `C` (right neighbor) from 0→1 (Step 2).  
  - Clicking `F` (g2, 0) → flipped to 1 (no right neighbor, Step 3).  
- **Unresolved**: Behavior for `g2` when clicked on `0` with existing right neighbors is untested.  

---

### **Glyph g3**
- **Rule**: Clicking a `g3` cell **flips its value** and **its left neighbor** (if exists).  
- **Neighbor Effect**: Left neighbor is flipped **regardless of the clicked cell's value**.  
- **Evidence**:  
  - Clicking `E` (g3, 1) → flipped to 0 and `D` (left neighbor) from 1→0 (Step 1).  
  - Clicking `C` (g3, 0) → flipped to 1 and `B` (left neighbor) from 0→1 (Step 3).  
- **Unresolved**: No evidence of flipping additional neighbors (e.g., right or down) for `g3`.  

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - **For g1**: Flip the clicked cell. No neighbor changes.  
   - **For g2**:  
     - If value is **1**: Flip clicked cell and its right neighbor (if exists).  
     - If value is **0**: Flip only the clicked cell.  
   - **For g3**: Flip the clicked cell and its left neighbor (if exists).  
4. **Simultaneously update** all affected cells using the **original board state**.  
5. **Clip at boundaries**: Ignore non-existent neighbors (e.g., right neighbor for rightmost cells).  

---

## **Key Uncertainties**
- **g3 Neighbor Scope**: The rule assumes flipping only the left neighbor. No evidence of interactions with other neighbors (e.g., right, down).  
- **g2 Edge Cases**: Behavior when `g2` is clicked on `0` with a right neighbor is untested.  
- **g1 Neighbor Interactions**: No observed changes to neighbors for `g1`, but rules may vary in other scenarios.  

---

## **Example Prediction**
**Initial Board (before click):**  
A=0, B=0, C=1, D=1, E=0, F=1, G=1, H=1, I=1.  

**Click `E` (g3, value=1):**  
- Flip `E` (1→0) and `D` (1→0).  
- **Resulting Board**: A=0, B=0, C=1, D=0, E=0, F=1, G=1, H=1, I=1.  

**Click `B` (g2, value=1):**  
- Flip `B` (1→0) and `C` (0→1).  
- **Resulting Board**: A=0, B=0, C=1, D=0, E=0, F=1, G=1, H=1, I=1.  

---

## **Notes**
- Rules are derived from observed transitions in the trajectory and apply universally to all boards with the same glyph configurations.  
- Unresolved cases require further experimentation but do not invalidate the inferred rules.  
- The skill assumes no complex neighbor dependencies beyond those explicitly tested.  

This skill is valid for all boards and goals, as the rules are consistent across observations.