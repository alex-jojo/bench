---
name: state-prediction-p03-h15
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Rule:** When a g1 cell is clicked and its original value is **1**, the **clicked cell flips** and its **down and right neighbors** also flip.  
**Evidence:**  
- Trajectory H15, Step 5: Clicking **B (g1)** (original value 1) flipped **B** (1→0), **E** (0→1), and **C** (1→0).  
- No data exists for g1 clicked on 0.  

**Application:**  
- If a g1 cell is **1**, flip the cell and its **down and right neighbors** (if within bounds).  
- If a g1 cell is **0**, the effect is **untested** and unknown.

---

## Glyph g2
**Rule:** When a g2 cell is clicked, the **clicked cell flips**. **No neighbors are affected**, regardless of the original value.  
**Evidence:**  
- Trajectory H15, Step 1: Clicking **A (g2)** (original 1) flipped **A** (1→0).  
- Step 3: Clicking **F (g2)** (original 0) flipped **F** (0→1).  
- Step 4: Clicking **C (g2)** (original 1) flipped **C** (1→0).  

**Application:**  
- Flip the **clicked cell only** (no neighbor changes).  

---

## Glyph g3
**Rule:** When a g3 cell is clicked, the **clicked cell flips**. **No neighbors are affected**, regardless of the original value.  
**Evidence:**  
- Trajectory H15, Step 2: Clicking **E (g3)** (original 1) flipped **E** (1→0).  

**Application:**  
- Flip the **clicked cell only** (no neighbor changes).  

---

## Notes
- **Unresolved Cases:**  
  - g1's behavior when clicked on 0 is **untested**.  
  - g2 and g3's rules are **confirmed** for both 0 and 1 based on observed flips.  
- **Boundary Handling:** Neighbors outside the grid (e.g., top row, leftmost column) are **ignored**.  
- **Simultaneous Updates:** All changes are applied using the **original board state** before the click.  

This skill can be used to predict board states after a single click on any board with these glyphs.
