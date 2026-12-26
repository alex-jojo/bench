

# Skill: Transition Rules for Glyphs g1, g2, and g3 in Instance P11

## Overview
Each glyph (g1, g2, g3) follows a **value-dependent transition rule**. Clicking a cell toggles its value (0 ↔ 1) and may affect specific neighbors based on the clicked cell's original value. Neighbors are defined as adjacent cells (down, up, left, right, or diagonal), and changes are applied simultaneously using the original board state. The rules apply independently of the goal and remaining clicks.

---

## Glyph-Specific Rules

### **g1**  
**Rule**:  
- **If clicked cell is 0**: Flip the cell **and its down neighbor** (cell directly below).  
- **If clicked cell is 1**: Flip the cell **and its left neighbor** (cell directly to the left).  
- **Boundary Handling**: If no neighbor exists (e.g., top row for down, leftmost column for left), the neighbor is ignored.  

**Evidence**:  
- Clicking **F (g1, 0)** flipped **F (0→1)** and **I (0→1)**.  
- Clicking **G (g1, 1)** flipped **G (1→0)** and **F (1→0)**.  
- Clicking **B (g1, 1)** flipped **B (1→0)** and **E (1→0)**.  

**Application**:  
- For any g1 cell, check its original value.  
- If **0**, flip the cell and its down neighbor (if exists).  
- If **1**, flip the cell and its left neighbor (if exists).  

---

### **g2**  
**Rule**:  
- **Always flip the clicked cell** (0 ↔ 1).  
- **No neighbor interactions** are observed in the trajectory.  

**Evidence**:  
- Clicking **D (g2, 0)** flipped **D (0→1)**.  
- Clicking **E (g2, 1)** flipped **E (1→0)**.  
- No steps show changes to neighbors for g2.  

**Application**:  
- For any g2 cell, toggle its value. Neighbors remain unchanged.  

---

### **g3**  
**Rule**:  
- **If clicked cell is 0**: Flip the cell **and its right neighbor** (cell directly to the right).  
- **If clicked cell is 1**: Flip the cell **and its down-right neighbor** (diagonally down-right).  
- **Boundary Handling**: If no neighbor exists (e.g., rightmost column for right, bottom-right corner for down-right), the neighbor is ignored.  

**Evidence**:  
- Clicking **H (g3, 0)** flipped **H (0→1)** and **I (1→0)**.  
- Clicking **A (g3, 1)** flipped **A (1→0)** and **E (0→1)**.  
- Clicking **I (g3, 1)** flipped **I (1→0)** (no down-right neighbor).  

**Application**:  
- For any g3 cell, check its original value.  
- If **0**, flip the cell and its right neighbor (if exists).  
- If **1**, flip the cell and its down-right neighbor (if exists).  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - **g1**: Flip the cell and its down/left neighbor (based on value).  
   - **g2**: Flip the cell only.  
   - **g3**: Flip the cell and its right/down-right neighbor (based on value).  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at board boundaries**: Ignore neighbors that are out of bounds.  

---

## Unresolved Cases
- **g2 Neighbor Interactions**: No evidence of neighbor effects for g2. The rule assumes no interactions.  
- **Boundary Conditions**: Rules assume neighbors exist; edge cases (e.g., corner cells) may require adjustments.  
- **g3 Down-Right Neighbor**: No steps show down-right neighbor flips for g3 when the cell is 0.  
- **g1 Left Neighbor**: No steps show left neighbor flips for g1 when the cell is 1.  

---

## Example Prediction
**Scenario**: Clicking **E (g2, 0)**.  
**Outcome**: E flips to 1. Neighbors remain unchanged.  

**Scenario**: Clicking **H (g3, 0)**.  
**Outcome**: H flips to 1, and I (right neighbor) flips to 0.  

**Scenario**: Clicking **G (g1, 1)**.  
**Outcome**: G flips to 0, and F (left neighbor) flips to 0.  

---

## Notes
- This skill is derived from the observed transitions in the trajectory and applies to all boards in the instance.  
- Neighbor interactions are inferred from the trajectory and may require further testing for edge cases.  
- The rules assume no chained effects and apply simultaneously using the original board state.