---
name: state-prediction-p03-h13
description: |
  Provisional Skill for Instance P03
---

# Provisional Skill for Instance P03

This skill infers the state transition rules for each glyph (g1, g2, g3) based on the observed trajectory H13. The rules apply independently of the goal and remaining clicks, and changes are applied simultaneously using the original board state.

---

## Glyph g1

**Evidence**:  
- Clicking **B** (g1) when its value was **0** toggled it to **1** (step 4 of H13).  
  - Before: `101100110` (B=0)  
  - After: `111100110` (B=1)  
  - No other cells changed.  

**Rule**:  
- When a **g1** cell is **0**, clicking it toggles the cell to **1**.  
- **Unconfirmed**: The effect of clicking a **g1** cell when it is **1** is not observed in this trajectory.  

---

## Glyph g2

**Evidence**:  
- Clicking **A** (g2) when its value was **1** toggled it to **0** (step 6 of H13).  
  - Before: `111000110` (A=1)  
  - After: `011000110` (A=0)  
  - No other cells changed.  

**Rule**:  
- When a **g2** cell is **1**, clicking it toggles the cell to **0**.  
- **Unconfirmed**: The effect of clicking a **g2** cell when it is **0** is not observed in this trajectory.  

---

## Glyph g3

**Evidence**:  
- Clicking **D** (g3) when its value was **0** toggled it to **1** (step 1 of H13).  
  - Before: `101010010` (D=0)  
  - After: `101110010` (D=1)  
- Clicking **E** (g3) when its value was **1** toggled it to **0** (step 2 of H13).  
  - Before: `101110010` (E=1)  
  - After: `101100010` (E=0)  
- Clicking **G** (g3) when its value was **0** toggled it to **1** (step 3 of H13).  
  - Before: `101100010` (G=0)  
  - After: `101100110` (G=1)  
- Clicking **D** (g3) when its value was **1** toggled it to **0** (step 5 of H13).  
  - Before: `111100110` (D=1)  
  - After: `111000110` (D=0)  

**Rule**:  
- Clicking a **g3** cell toggles its value **regardless of its current state** (0 → 1 or 1 → 0).  
- No neighboring cells are affected.  

---

## Application Procedure

To predict the board state after a click:  
1. Identify the glyph of the clicked cell.  
2. If the glyph is **g3**, toggle the clicked cell’s value (0 ↔ 1).  
3. If the glyph is **g1** or **g2**, check the clicked cell’s value before the click:  
   - **g1**: Toggle to **1** only if the cell was **0**.  
   - **g2**: Toggle to **0** only if the cell was **1**.  
   - **Unconfirmed cases** (e.g., g1=1 or g2=0) are **not supported** by the evidence and should be treated as **unknown**.  

---

## Unresolved Cases

- **g1** and **g2** rules are **not fully confirmed** due to limited data.  
- The observed behavior of **g3** is consistent across all clicks, but **no evidence** exists for interactions with neighboring cells.  
- This skill applies to this instance but may require **additional testing** to generalize to other boards.
