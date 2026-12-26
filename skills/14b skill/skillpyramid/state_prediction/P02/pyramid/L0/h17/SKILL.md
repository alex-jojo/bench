---
name: state-prediction-p02-h17
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1
**Supporting Evidence**:  
- Only one observed click on a g1 cell (button F) in step 6 of trajectory H17.  
  - **Before**: F = 0  
  - **After**: F = 1  
  - No other cells changed.  

**Rule**:  
Clicking a g1 cell with value **0** flips it to **1**. No neighbor effects observed.  
**Uncertainty**: Insufficient data to determine behavior for g1 cells with value **1** or neighbor interactions.

---

## Glyph g2
**Supporting Evidence**:  
- Multiple observed clicks on g2 cells (buttons C, D, E) in trajectory H17.  
  - **Example 1**: Clicking E (value 1) flipped it to 0 (step 1).  
  - **Example 2**: Clicking D (value 0) flipped it to 1 (step 2).  
  - **Example 3**: Clicking C (value 1) flipped it to 0 (step 4).  
  - **Example 4**: Clicking D (value 1) flipped it to 0 (step 5).  
  - **Example 5**: Clicking C (value 0) flipped it to 1 (step 7).  

**Rule**:  
Clicking a g2 cell **flips its own value** (0 ↔ 1) **regardless of its initial state**. No neighbor cells are affected.  

**Application**:  
- When a g2 cell is clicked, toggle its value.  
- Ignore neighboring cells.  

---

## Glyph g3
**Supporting Evidence**:  
- No observed clicks on any g3 cells (buttons B, G, I) in trajectory H17.  

**Rule**:  
**Unknown**. No data to infer transition rules for g3.  

**Application**:  
- Cannot determine behavior; further observations required.  

---

## Summary  
- **g2**: Flips clicked cell only.  
- **g1**: Flips 0 to 1 (1 case observed).  
- **g3**: No data.  

**Cited Trajectory**: H17 (steps 1–7).
