---
name: state-prediction-p04-h09
description: |
  Provisional Skill for Instance P04
---

# Provisional Skill for Instance P04

## Glyph g1  
**Observed Rule:**  
- Clicking a **0** cell with glyph `g1` toggles it to **1**.  
- **Evidence:**  
  - Trajectory H09, Step 1: Clicking `I` (g1, 0) → `I` becomes 1.  
  - Trajectory H09, Step 4: Clicking `G` (g1, 0) → `G` becomes 1.  
- **Untested Possibility:**  
  - Clicking a **1** cell with `g1` may toggle it to **0**, but this is not confirmed by observations.  

**Application:**  
When clicking a `g1` cell:  
- If the cell is **0**, toggle it to **1**.  
- If the cell is **1**, assume it toggles to **0** (untested).  

---

## Glyph g2  
**Observed Rule:**  
- Clicking a **1** cell with glyph `g2` toggles it to **0**.  
- **Evidence:**  
  - Trajectory H09, Step 2: Clicking `F` (g2, 1) → `F` becomes 0.  
  - Trajectory H09, Step 5: Clicking `B` (g2, 1) → `B` becomes 0.  
- **Untested Possibility:**  
  - Clicking a **0** cell with `g2` may have a different effect (e.g., toggle to 1 or affect neighbors), but this is not confirmed.  

**Application:**  
When clicking a `g2` cell:  
- If the cell is **1**, toggle it to **0**.  
- If the cell is **0**, behavior is unknown (untested).  

---

## Glyph g3  
**Observed Rule:**  
- Clicking a **0** cell with glyph `g3` toggles **itself** and its **immediate left neighbor** (if in bounds).  
- **Evidence:**  
  - Trajectory H09, Step 3: Clicking `C` (g3, 0) → `B` (left neighbor) and `C` toggle from 0→1.  
- **Untested Possibility:**  
  - Clicking a **1** cell with `g3` may have a different effect (e.g., toggle itself and right neighbor, or no change), but this is not confirmed.  

**Application:**  
When clicking a `g3` cell:  
- If the cell is **0**, toggle **itself** and the **cell to its left** (if within bounds).  
- If the cell is **1**, behavior is unknown (untested).  

---

## Summary  
- **Confirmed Rules:**  
  - `g1`: 0→1.  
  - `g2`: 1→0.  
  - `g3`: 0→toggle self and left neighbor.  
- **Unresolved Cases:**  
  - Effects of clicking **1** on `g1` or `g3`, and **0** on `g2`.  
- **Application Notes:**  
  - Changes apply simultaneously using the original board state.  
  - Boundary clipping applies (e.g., leftmost column has no left neighbor).  
  - Rules are glyph-specific and independent of goals or remaining clicks.  

This skill is provisional and based on the single trajectory H09. Further observations are needed to confirm rules for untested cases.
