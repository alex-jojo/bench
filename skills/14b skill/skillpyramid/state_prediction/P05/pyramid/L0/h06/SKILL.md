---
name: state-prediction-p05-h06
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1
**Rule**: Clicking a `g1` button flips the clicked cell and the cell directly below it (if it exists).  
**Evidence**:  
- Trajectory H06: Clicking **B** (g1, row 1, column 2) flipped **B** (from 1 to 0) and **E** (from 0 to 1).  
- Trajectory H06: Clicking **H** (g1, row 3, column 2) flipped **H** (from 0 to 1), with no cell below to flip.  

**Application**:  
- For a `g1` click at position `(row, col)`, flip the cell at `(row, col)` and `(row+1, col)` (if within bounds).  

---

## Glyph g3
**Rule**: Clicking a `g3` button flips the clicked cell and the cell directly to its right (if it exists).  
**Evidence**:  
- Trajectory H06: Clicking **D** (g3, row 2, column 1) flipped **D** (from 0 to 1) and **E** (from 1 to 0).  
- Trajectory H06: Clicking **I** (g3, row 3, column 3) flipped **I** (from 1 to 0), with no cell to the right.  

**Application**:  
- For a `g3` click at position `(row, col)`, flip the cell at `(row, col)` and `(row, col+1)` (if within bounds).  

---

## Glyph g2
**Rule**: Insufficient data to determine the transition rule for `g2`.  
**Observations**:  
- No clicks on `g2` buttons (A, C, G) in trajectory H06.  
- Cannot infer behavior from untested cases.  

**Application**:  
- Requires further observations involving `g2` clicks to define the rule.  

---

### Summary
- **g1** and **g3** rules are fully determined based on observed transitions.  
- **g2** remains undetermined due to lack of clicks in the provided trajectory.  
- Apply the inferred rules to new boards, ensuring boundary checks for neighbor validity.
