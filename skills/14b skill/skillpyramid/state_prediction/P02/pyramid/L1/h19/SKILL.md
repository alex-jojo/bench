---
name: state-prediction-p02-h19
description: |
  Transition Skill for Instance P02 using glyph-state-conditional-toggle
---

# Transition Skill for Instance P02

## Glyph g1
**Evidence**:  
- Clicking **A (g1)** when it was `1` flipped **A** to `0` and **D** (cell below) to `1` (Trajectory H19, Step 1).  
- Clicking **H (g1)** when it was `1` flipped **H** to `0` (no cell below, so only self-flip) (Trajectory H19, Step 2).  

**Rule**:  
When a `g1` cell is clicked **while it is `1`**, it flips itself to `0` and flips the cell **directly below** (if within bounds).  

**Unresolved Cases**:  
- No evidence for `g1` clicked on `0`.  
- No evidence for `g1` at board boundaries (e.g., bottom row).  

---

## Glyph g3  
**Evidence**:  
- Clicking **I (g3)** when it was `0` flipped **I** to `1` (Trajectory H19, Step 3).  
- Clicking **B (g3)** when it was `0` flipped **B** to `1` (Trajectory H19, Step 4).  

**Rule**:  
When a `g3` cell is clicked **while it is `0`**, it flips itself to `1`.  

**Unresolved Cases**:  
- No evidence for `g3` clicked on `1`.  
- No evidence for neighbor interactions (e.g., adjacent cells).  

---

## Glyph g2  
**Evidence**:  
- No clicks on any `g2` cell in the trajectory (C, D, E).  

**Unresolved Cases**:  
- No observations to infer transition rules.  

---

## Application
- [reuse skill: glyph-state-conditional-toggle | when: glyph-specific neighbor toggles | provides: conditional neighbor effects based on pre-click value]  
- This skill delegates all glyph-specific state transitions to the shared capability, which applies rules based on the clicked cell's original value (0/1), glyph type, and board boundaries. For g2, the shared skill ensures no neighbor effects are applied regardless of value.  

## Summary  
- **g1** and **g3** have partial rules based on observed transitions, implemented via `glyph-state-conditional-toggle`.  
- **g2** behavior is handled by the shared capability (no neighbor effects).  
- Rules apply to the original board state **before** the click, with simultaneous updates handled by the shared skill.
