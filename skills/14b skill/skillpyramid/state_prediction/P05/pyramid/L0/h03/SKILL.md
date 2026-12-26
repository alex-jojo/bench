---
name: state-prediction-p05-h03
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g2 Rules  
**Evidence**:  
- Clicking **A** (g2, value 1) flipped it to 0.  
- Clicking **C** (g2, value 0) flipped it to 1.  

**Rule**:  
When a **g2** cell is clicked, it **flips its own value** (0 ↔ 1), and **no neighbors** are affected.  

**Application**:  
- For any g2 cell, clicking it toggles its state.  
- No boundary checks needed for neighbors (none are affected).  

---

## Glyph g3 Rules  
**Evidence**:  
- Clicking **D** (g3, value 0) flipped it to 1 and its **right neighbor E** (0 → 1).  
- Clicking **E** (g3, value 1) flipped it to 0 and its **right neighbor F** (0 → 1).  
- Clicking **I** (g3, value 1) flipped it to 0 (no right neighbor exists, so no effect on others).  

**Rule**:  
When a **g3** cell is clicked, it **flips its own value** (0 ↔ 1) and **flips the cell to its right** (if within bounds).  

**Application**:  
- For any g3 cell, clicking it toggles its state and the state of the cell **immediately to the right**.  
- If the clicked cell is in the **rightmost column**, only the cell itself is toggled.  

---

## Glyph g1 Rules  
**Evidence**:  
- No recorded clicks on g1 cells (**B**, **F**, **H**) in the provided trajectory.  

**Rule**:  
**Unknown**.  
- No observations of g1 behavior in this trajectory.  
- Cannot infer rules from this data alone.  

**Application**:  
- Rules for g1 require additional observations to determine.  

---

## Summary  
- **g2**: Toggle self only.  
- **g3**: Toggle self and right neighbor (if exists).  
- **g1**: Rules not determined from this trajectory.  

**Trajectory ID**: H03  
**Unresolved Cases**: g1 behavior.
