---
name: state-prediction-p08-h15
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1
**Evidence:**  
- Clicked on E (value 0) in trajectory H15. The clicked cell (E) flipped from 0 to 1. No other cells changed.  
- Clicked on I (value 0) in trajectory H15. The clicked cell (I) flipped from 0 to 1. No other cells changed.  

**Rule:**  
When a cell with glyph g1 is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Application:**  
If a g1 cell is clicked and its value is 0, flip it to 1. If its value is 1, the effect is **untested** (no evidence in this trajectory).  

---

## Glyph g2
**Evidence:**  
- Clicked on C (value 0) in trajectory H15. The clicked cell (C) flipped from 0 to 1. No other cells changed.  

**Rule:**  
When a cell with glyph g2 is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Application:**  
If a g2 cell is clicked and its value is 0, flip it to 1. If its value is 1, the effect is **untested** (no evidence in this trajectory).  

---

## Glyph g3
**Evidence:**  
- Clicked on F (value 0) in trajectory H15. The clicked cell (F) flipped from 0 to 1. No other cells changed.  

**Rule:**  
When a cell with glyph g3 is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Application:**  
If a g3 cell is clicked and its value is 0, flip it to 1. If its value is 1, the effect is **untested** (no evidence in this trajectory).  

---

## Notes on Uncertainty  
- All observed clicks in the trajectory involved cells with value **0**. The behavior when clicking a **1** (e.g., flipping to 0 and potentially affecting neighbors) is **not determined** by this data.  
- The rules for glyphs g1, g2, and g3 are identical in the observed cases: clicking a 0 flips the cell to 1 with no neighbor changes.  
- The rules apply **independently of the goal** and remaining clicks, as specified.  

**Trajectory ID:** H15  
**Observations:** All clicks on 0s resulted in flipping only the clicked cell. No neighbor changes observed.
