---
name: state-prediction-p09-h20
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1
**Rule:** Clicking a cell with glyph g1 flips only the clicked cell itself.  
**Evidence:**  
- Step 1: Clicking D (g1, value 1) flipped D from 1 to 0. No other cells changed.  
- No data for g1 clicked on 0 (uncertainty remains).  

**Application:**  
When clicking a g1 cell, flip its value (0 ↔ 1) and leave all neighbors unchanged.  

---

## Glyph g2  
**Rule:** Clicking a cell with glyph g2 flips the clicked cell and its **up** and **left** neighbors.  
**Evidence:**  
- Step 2: Clicking F (g2, value 0) flipped F (0→1), C (0→1), and E (0→1).  
- Step 4: Clicking F (g2, value 1) flipped F (1→0), C (1→0), and E (1→0).  

**Application:**  
When clicking a g2 cell:  
1. Flip the clicked cell.  
2. Flip its **up** neighbor (row-1, same column) and **left** neighbor (same row, column-1), if they exist.  

---

## Glyph g3  
**Rule:** Clicking a cell with glyph g3 flips only the clicked cell itself.  
**Evidence:**  
- Step 3: Clicking H (g3, value 0) flipped H from 0 to 1. No other cells changed.  
- No data for g3 clicked on 1 (uncertainty remains).  

**Application:**  
When clicking a g3 cell, flip its value (0 ↔ 1) and leave all neighbors unchanged.  

---

## Unresolved Cases  
- **g1 and g3 on 0:** No observed clicks on g1 or g3 when their value was 0.  
- **g3 on 1:** No data to confirm behavior if a g3 cell with value 1 is clicked.  

These rules are inferred from the given trajectory and apply to all boards with the same glyphs. Use the above procedures to predict board states for future tasks.
