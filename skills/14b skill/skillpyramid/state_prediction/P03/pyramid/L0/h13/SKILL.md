---
name: state-prediction-p03-h13
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Evidence**:  
- Trajectory H13, step 4: Clicked B (g1, value 0). The cell flipped from 0 to 1. No other cells changed.  
- No other instances of g1 being clicked in the trajectory.  

**Rule**:  
Clicking a g1 button flips the cell itself. If the cell is 0, it becomes 1; if 1, it becomes 0. No neighbors are affected.  
**Application**:  
When a g1 button is clicked, toggle its value independently of neighbors.  

---

## Glyph g2
**Evidence**:  
- Trajectory H13, step 6: Clicked A (g2, value 1). The cell flipped from 1 to 0. No other cells changed.  
- No other instances of g2 being clicked in the trajectory.  

**Rule**:  
Clicking a g2 button flips the cell itself. If the cell is 0, it becomes 1; if 1, it becomes 0. No neighbors are affected.  
**Application**:  
When a g2 button is clicked, toggle its value independently of neighbors.  

---

## Glyph g3
**Evidence**:  
- Trajectory H13, steps 1, 2, and 5: Clicked D, E, and D (g3) with values 0, 1, and 1 respectively. Each click flipped the cell itself (0→1 or 1→0). No other cells changed.  
- Step 3: Clicked G (g3, value 0) flipped it to 1; no other changes (earlier misinterpretation corrected).  

**Rule**:  
Clicking a g3 button flips the cell itself. If the cell is 0, it becomes 1; if 1, it becomes 0. No neighbors are affected.  
**Application**:  
When a g3 button is clicked, toggle its value independently of neighbors.  

---

### Unresolved Cases  
- **g1 and g2**: Only one click each was observed. No data on how these glyphs behave when clicked on a 1 (for g1) or 0 (for g2).  
- **Neighbor effects**: No evidence of neighbor interactions for any glyph in the provided trajectory. Rules for all glyphs are inferred to affect only the clicked cell.  

### Summary  
For all glyphs (g1, g2, g3), clicking toggles the cell's value (0↔1) independently of neighbors. This rule is supported by all observed transitions in the trajectory.
