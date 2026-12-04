---
name: state-prediction-p11-h08
description: |
  Skill for Instance P11 with atomic cell-toggle reuse
---

# Skill for Instance P11

## Glyph g1
**Observations:** No clicks on g1 (B, F, G) were recorded in the trajectory. The state of these cells (B=0, F=1, G=0) remained unchanged across all steps.  
**Inference:** No evidence to determine the transition rule for g1. The rule for g1 remains **untested** and **unknown**.  
**Application:** Cannot be applied without further observations.

---

## Glyph g2
**Observations:**  
- Clicking **D (g2)** (value 0 → 1) in step 1: Only D toggled.  
- Clicking **C (g2)** (value 1 → 0) in step 2: Only C toggled.  
- Clicking **D (g2)** (value 1 → 0) in step 4: Only D toggled.  
- Clicking **E (g2)** (value 1 → 0) in step 5: Only E toggled.  

**Inference:**  
- Clicking a **g2 cell** triggers [reuse skill: cell-toggle | when: clicking a g2 cell | provides: toggle cell value].  
- This operation inverts the clicked cell's value (0 ↔ 1) without affecting neighbors.  
- The rule applies regardless of the clicked cell’s value (0 or 1).  

**Application:**  
- When clicking a g2 cell, delegate to [reuse skill: cell-toggle | when: clicking a g2 cell | provides: toggle cell value].  
- Example: Clicking C (value 1) changes it to 0, and no other cells are modified.  

---

## Glyph g3
**Observations:**  
- Clicking **H (g3)** (value 1 → 0) in step 3: H toggled to 0, and **I (right neighbor)** toggled to 1.  
- Clicking **I (g3)** (value 1 → 0) in step 6: Only I toggled (no right neighbor exists).  

**Inference:**  
- Clicking a **g3 cell with value 1** toggles itself and its **right neighbor** (if it exists).  
- No evidence for behavior when clicking a **g3 cell with value 0** (untested).  

**Application:**  
- When clicking a g3 cell with value **1**, toggle itself and the cell to its **right** (if within bounds).  
- If the cell is on the **right edge** (e.g., I), only toggle itself.  
- **Uncertainty:** Behavior for g3 cells with value 0 is **untested** and **unknown**.  

---

## Summary of Rules
- **g1:** No evidence; rule unknown.  
- **g2:** Toggle only the clicked cell via [reuse skill: cell-toggle].  
- **g3:** Toggle self and right neighbor (if exists) when value is 1.  

**Trajectory Evidence:**  
- g2 toggles: Steps 1, 2, 4, 5.  
- g3 toggles: Steps 3, 6.  
- g1: No clicks recorded.
