---
name: state-prediction-p04-h08
description: |
  Skill for Instance P04: Transition Rules for Glyphs g1, g2, g3
---

# Skill for Instance P04: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:** Clicking a **g1** cell flips the clicked cell (0→1 or 1→0) and has no effect on neighbors.  
**Evidence:**  
- **Step 1 (H08):** Clicked G (g1, original 0) → flipped to 1. No other changes.  
- **Step 3 (H08):** Clicked I (g1, original 1) → flipped to 0. No other changes.  
**Application:** When a g1 cell is clicked, toggle its value and ignore neighbors.

---

## Glyph g3
**Rule:** Clicking a **g3** cell flips the clicked cell and the cell **above** it (row-1, same column), regardless of the original value (0 or 1).  
**Evidence:**  
- **Step 2 (H08):** Clicked E (g3, original 1) → flipped E (1→0) and D (above E, 0→1).  
- **Step 4 (H08):** Clicked E (g3, original 0) → flipped E (0→1) and D (above E, 1→0).  
**Application:** When a g3 cell is clicked, toggle the clicked cell and the cell directly above it. Clip at board boundaries (e.g., no cell above row 1).

---

## Glyph g2
**Rule:** Clicking a **g2** cell **when it is 1** flips the clicked cell and the **right** and **down-left** neighbors.  
**Uncertainty:** No observed cases of clicking a g2 cell with value 0.  
**Evidence:**  
- **Step 5 (H08):** Clicked B (g2, original 1) → flipped B (1→0), right neighbor C (1→0), and down-left neighbor D (1→0).  
**Application:** When a g2 cell is clicked:  
- If the original value is **1**, flip the clicked cell, right neighbor, and down-left neighbor.  
- If the original value is **0**, the effect is **untested** and cannot be inferred from this trajectory.

---

## Notes
- Rules apply simultaneously using the original board state.  
- Neighbor updates depend on the **original values** of the clicked cell and affected neighbors.  
- This skill is derived from the trajectory H08 and does not assume behavior beyond the observed examples.
