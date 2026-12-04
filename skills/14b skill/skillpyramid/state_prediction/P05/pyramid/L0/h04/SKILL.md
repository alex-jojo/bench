---
name: state-prediction-p05-h04
description: |
  Skill for Instance P05: Glyph Transition Rules
---

# Skill for Instance P05: Glyph Transition Rules

## Glyph g1 (e.g., B, F, H)
**Observation:** Clicking **F (g1, state 0)** in step 3 of trajectory H04 flipped **F** (cell itself) and **I** (cell directly below).  
**Rule:** When a **g1** cell is clicked and is in state **0**, it flips the **cell itself** and the **cell directly below** (row+1, same column).  
**Unresolved:** No observations of g1 clicked on **1**. Cannot confirm if the rule differs for state 1.

---

## Glyph g2 (e.g., A, C, G)
**Observation:** Clicking **G (g2, state 0)** in step 2 and **G (g2, state 1)** in step 5 of trajectory H04 both flipped **G** (cell itself).  
**Rule:** When a **g2** cell is clicked, it always flips the **cell itself**, regardless of its state (0 or 1).  
**Unresolved:** No evidence of differing behavior for state 0 vs. 1; rule appears consistent.

---

## Glyph g3 (e.g., D, E, I)
**Observation:** Clicking **E (g3, state 1)** in step 1 and **E (g3, state 0)** in step 4 of trajectory H04 both flipped **E** (cell itself) and **F** (cell to the right).  
**Rule:** When a **g3** cell is clicked, it always flips the **cell itself** and the **cell to the right** (same row, column+1), regardless of its state (0 or 1).  
**Unresolved:** No evidence of boundary effects (e.g., rightmost column) in this instance.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's state (0 or 1)** before the click.
3. **Apply the rule**:
   - **g1 (0):** Flip the cell and the cell directly below.
   - **g2:** Flip the cell itself.
   - **g3:** Flip the cell and the cell to the right.
4. **Clip changes at board boundaries** (e.g., no cell below a bottom-row g1, no cell to the right of a rightmost-column g3).
5. **Update the board state** simultaneously using the original pre-click state.
