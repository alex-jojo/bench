---
name: state-prediction-p04-h16
description: |
  Provisional Skill for Instance P04
---

# Provisional Skill for Instance P04

## Glyph g1
**Observations**:  
- Clicking button **I** (g1) when it was `0` flipped it to `1` (Trajectory H16, Step 1).  
- Clicking button **G** (g1) when it was `0` flipped it to `1` (Trajectory H16, Step 3).  

**Rule**:  
When a cell with glyph **g1** is clicked:  
- If the cell was `0` before the click, it flips to `1`.  
- No other cells are affected.  

**Application**:  
- Identify the clicked cell (must be g1).  
- If its value was `0`, flip it to `1`.  
- Ignore all other cells.  

**Unresolved Cases**:  
No evidence for clicking a g1 cell with value `1`.  

---

## Glyph g2  
**Observations**:  
- Clicking button **B** (g2) when it was `1` flipped it to `0` and its right neighbor **C** to `1` (Trajectory H16, Step 2).  
- Clicking button **F** (g2) when it was `0` flipped it to `1` (Trajectory H16, Step 4).  

**Rule**:  
When a cell with glyph **g2** is clicked:  
- If the cell was `1` before the click:  
  - Flip the cell to `0`.  
  - Flip its **right neighbor** (if within bounds) to `1`.  
- If the cell was `0` before the click:  
  - Flip the cell to `1`.  
  - No other cells are affected.  

**Application**:  
- Identify the clicked cell (must be g2).  
- If its value was `1`:  
  - Flip it to `0`.  
  - Flip the cell to its right (if it exists) to `1`.  
- If its value was `0`:  
  - Flip it to `1`.  

**Unresolved Cases**:  
- No evidence for clicking a g2 cell with value `1` at the rightmost column (e.g., column 3).  

---

## Glyph g3  
**Observations**:  
- No clicks on cells with glyph **g3** (buttons A, C, E) in the provided trajectory.  

**Rule**:  
**Unknown**. No observations to infer behavior.  

**Application**:  
- Cannot be determined from this trajectory.  

**Unresolved Cases**:  
- All possible scenarios (clicking g3 cells with values `0` or `1`) are untested.  

---

### Notes  
- Rules are based on the single trajectory H16.  
- **g3** remains undetermined due to lack of interaction data.  
- Rules apply **only to the original board state** before the click, with simultaneous updates.  
- Boundary clipping is enforced (e.g., no out-of-bounds neighbor updates).
