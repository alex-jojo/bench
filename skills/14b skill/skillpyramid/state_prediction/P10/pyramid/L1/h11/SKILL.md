---
name: state-prediction-p10-h11
description: |
  Skill for Instance P10 with reused toggle operation
---

# Skill for Instance P10

## Glyph g1 Rules
**Observations:**
- Clicking **D (g1)** when it was **1** (step 2): D flipped to 0. No other changes.
- Clicking **D (g1)** when it was **0** (step 6): D flipped to 1. No other changes.

**Rule:**  
[reuse skill: toggle-clicked-cell-value | when: g1 cell clicked | provides: toggle cell value unconditionally]  
**Supporting Evidence:**  
- Trajectory H11, steps 2 and 6 show D (g1) flips unconditionally when clicked.  
**Application:**  
When a **g1** cell is clicked, its value is flipped (0→1 or 1→0) using the shared toggle operation. No neighbor changes are observed.

---

## Glyph g2 Rules
**Observations:**
- Clicking **E (g2)** when it was **0** (step 1): E flipped to 1. No other changes.
- Clicking **G (g2)** when it was **0** (step 3): G flipped to 1. No other changes.
- Clicking **G (g2)** when it was **1** (step 5): G flipped to 0, and **H (right neighbor)** flipped to 1.

**Rule:**  
- If the clicked **g2** cell is **0**, [reuse skill: toggle-clicked-cell-value | when: g2 cell clicked | provides: toggle cell value unconditionally]  
- If the clicked **g2** cell is **1**, flip the clicked cell and its **right neighbor** (clip at board boundaries).  
**Supporting Evidence:**  
- Trajectory H11, steps 1, 3, and 5 confirm the conditional neighbor effect for g2.  
**Application:**  
- When clicking a **g2** cell:  
  - If the cell is **0**, use the shared toggle operation.  
  - If the cell is **1**, flip it and its **right neighbor** (clip at board boundaries).  

---

## Glyph g3 Rules
**Observations:**
- Clicking **A (g3)** when it was **1** (step 4): A flipped to 0. No other changes.

**Rule:**  
[reuse skill: toggle-clicked-cell-value | when: g3 cell clicked | provides: toggle cell value unconditionally]  
**Supporting Evidence:**  
- Trajectory H11, step 4 shows A (g3) flips when it was 1.  
**Application:**  
- When clicking a **g3** cell, use the shared toggle operation to flip its value (0→1 or 1→0).  
**Uncertainty:**  
- No evidence is provided for the behavior of **g3** when clicked on a **0**. The rule may still apply unconditionally, but this remains unverified.  

---

## Summary
- **g1** and **g3** now use the shared toggle operation for unconditional cell flipping.  
- **g2** has a conditional rule: use shared toggle for 0-value cells, but apply explicit neighbor flipping for 1-value cells.  
- All rules apply **simultaneously** using the original board state, and **no chained clicks** are triggered.  
- **Unresolved Cases:** The behavior of **g3** when clicked on a **0** is not determined by the provided data.
