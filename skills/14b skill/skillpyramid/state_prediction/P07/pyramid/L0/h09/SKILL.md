---
name: state-prediction-p07-h09
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Glyph g1
**Rule:** Clicking a `g1` cell flips the clicked cell **regardless of its value** (0→1 or 1→0). No neighbors are affected.  
**Supporting Evidence:**  
- In trajectory H09, clicking `C` (g1, value 0) flipped it to 1. No other cells changed.  
- No other observations of `g1` clicks, but the single example supports a rule of self-flip only.  

**Unresolved Cases:**  
- Only one observed click on `g1`. No evidence for neighbor effects or conditional behavior (e.g., 0 vs. 1).  

---

## Glyph g2
**Rule:** Clicking a `g2` cell flips the clicked cell **regardless of its value** (0→1 or 1→0). No neighbors are affected.  
**Supporting Evidence:**  
- Clicking `F` (g2, value 0) flipped it to 1 (step 1 of H09).  
- Clicking `A` (g2, value 1) flipped it to 0 (step 3 of H09).  
- No neighbor changes in either case.  

**Unresolved Cases:**  
- No evidence of neighbor effects, even for 0 or 1 values.  

---

## Glyph g3
**Rule:**  
- If the clicked `g3` cell is **1**, it flips itself and its **left neighbor** (if within bounds).  
- If the clicked `g3` cell is **0**, it flips only itself.  

**Supporting Evidence:**  
- Clicking `B` (g3, value 1) flipped itself to 0 and its left neighbor `A` (value 1) to 0 (step 2 of H09).  
- Clicking `D` (g3, value 0) flipped only itself to 1 (step 4 of H09).  

**Unresolved Cases:**  
- No evidence for other neighbor interactions (e.g., up, down, right).  
- No examples of clicking `g3` on the leftmost column (e.g., column 1) with value 1 (would left neighbor exist?).  

---

## Application Procedure
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check its value (0 or 1) **before** the click.  
3. Apply the rule for its glyph:  
   - **g1/g2:** Flip only the clicked cell.  
   - **g3:** Flip the clicked cell and its left neighbor (if exists) **only if** the clicked cell was 1.  
4. Update the board **simultaneously** using the original values.  

**Example:**  
If clicking `B` (g3, value 1) on a board with `A=1`, the result is `B=0` and `A=0`.  

**Note:** Rules apply to all boards, but edge cases (e.g., leftmost column for g3) require boundary checks.
