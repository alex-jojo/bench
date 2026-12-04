---
name: state-prediction-p06-h19
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1 (Transition Rule)
**Observations**:  
- Clicking **E** (g1, value 1) toggled it to 0, with no other changes.  

**Rule**:  
- Clicking a **g1** cell toggles its value (0 ↔ 1). No other cells are affected.  

**Uncertainty**:  
- No observed cases of clicking a **g1** cell with value 0. The rule assumes symmetry (0→1 and 1→0) but this remains untested.

---

## Glyph g2 (Transition Rule)
**Observations**:  
1. **Clicking H** (g2, value 0):  
   - Toggled **H** (self), **E** (up), and **G** (left).  
2. **Clicking C** (g2, value 1):  
   - Toggled **C** (self) and **B** (left).  

**Rule**:  
- If the clicked **g2** cell is **0**: Toggle itself, the cell **above** (if exists), and the cell **left** (if exists).  
- If the clicked **g2** cell is **1**: Toggle itself and the cell **left** (if exists).  

**Application Procedure**:  
- Identify the clicked cell’s value (0 or 1).  
- Apply the corresponding toggle pattern:  
  - For **0**: Toggle self, up, and left.  
  - For **1**: Toggle self and left.  
- Clip changes at board boundaries (e.g., no effect for out-of-bounds cells).  

**Unresolved Case**:  
- No observed data for **g2** cells with value 0 in edge positions (e.g., row 1, column 1) to confirm boundary behavior.

---

## Glyph g3 (Transition Rule)
**Observations**:  
- Clicking **F**, **B**, or **D** (g3, value 1) toggled them to 0, with no other changes.  

**Rule**:  
- Clicking a **g3** cell with value **1** toggles it to 0. No other cells are affected.  

**Uncertainty**:  
- No observed cases of clicking a **g3** cell with value 0. The reverse transition (0→1) remains untested.  

---

## Summary of Applicability
- **g1**: Toggle self only.  
- **g2**: Toggle self and up/left (depending on initial value).  
- **g3**: Toggle self from 1→0.  

**Tested Conditions**:  
- g1: 1→0 (Trajectory H19, step 5).  
- g2: 0→1 (H19, step 3), 1→0 (H19, step 6).  
- g3: 1→0 (H19, steps 1, 2, 4).  

**Untested Possibilities**:  
- g1: 0→1.  
- g2: 0 in edge positions, 1 in edge positions.  
- g3: 0→1.  

This skill is grounded in the observations from Trajectory H19 and adheres to the rules of simultaneous, boundary-clipped transitions.
