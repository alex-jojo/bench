---
name: state-prediction-p05-h15
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1
**Evidence**:  
- Clicking **B** (g1) in state `011100011` (initial) caused **B** (from 1→0) and **E** (from 0→1).  
- Clicking **H** (g1) in state `001110011` caused **H** (from 1→0) with no other changes.  
- Clicking **B** (g1) in state `001110001` caused **B** (from 0→1) and **E** (from 1→0).  

**Rule**:  
When a **g1** cell is clicked:  
- The **clicked cell** is flipped (0↔1).  
- The **cell directly below** (down) is flipped **if within bounds**.  

**Application**:  
For any g1 cell, flipping it and the cell directly below (if valid) applies. For example:  
- Clicking **B** (row 1, col 2) affects **E** (row 2, col 2).  
- Clicking **H** (row 3, col 2) affects no cells below (boundary).  

---

## Glyph g3  
**Evidence**:  
- Clicking **I** (g3) in state `011100001` caused **I** (from 1→0) with no other changes.  

**Rule**:  
When a **g3** cell is clicked:  
- The **clicked cell** is flipped (0↔1).  
- **No other cells** are affected in this trajectory.  

**Uncertainty**:  
This is based on a single observation. The rule for g3 may involve additional neighbors, but no evidence exists to confirm or refute this.  

---

## Glyph g2  
**Observation**:  
No g2 cells were clicked in the trajectory. No changes to g2 cells (A, C, G) were observed.  

**Conclusion**:  
Insufficient data to determine the transition rule for **g2**.  

---

### Summary  
- **g1**: Flip clicked cell and directly below (if valid).  
- **g3**: Flip clicked cell only (tentative).  
- **g2**: No evidence.  

**Trajectory ID**: H15  
**Cited Observations**: Steps 1, 2, 3, 4.
