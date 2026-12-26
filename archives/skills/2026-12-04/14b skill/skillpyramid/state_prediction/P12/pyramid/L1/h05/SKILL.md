---
name: state-prediction-p12-h05
description: |
  Skill for Instance P12
---

# Skill for Instance P12

## Glyph g1 (Buttons B, F, I)
**Rule:** [reuse skill: cell-toggle | when: g1 cell is clicked | provides: toggle cell's value]  
**Evidence:**  
- **Trajectory H05, Step 1:** Clicking B (g1, 0) → toggled to 1.  
- **Trajectory H05, Step 3:** Clicking I (g1, 0) → toggled to 1.  
**Unresolved Case:** No evidence confirms whether clicking a g1 cell with value 1 toggles it to 0. This remains untested.  

## Glyph g3 (Buttons C, G, H)
**Rule:** [reuse skill: cell-toggle | when: g3 cell is clicked | provides: toggle cell's value]  
**Evidence:**  
- **Trajectory H05, Step 2:** Clicking H (g3, 1) → toggled to 0.  
- **Trajectory H05, Step 4:** Clicking C (g3, 0) → toggled to 1.  
- **Trajectory H05, Step 7:** Clicking G (g3, 1) → toggled to 0.  
**Unresolved Case:** None. All observed transitions align with the toggle rule.  

## Glyph g2 (Buttons A, D, E)
**Rule:** [reuse skill: cell-toggle | when: g2 cell is clicked | provides: toggle cell's value]  
**Evidence:**  
- **Trajectory H05, Step 8:** Clicking A (g2, 0) → toggled to 1.  
**Unresolved Case:** No evidence confirms whether clicking a g2 cell with value 1 toggles it to 0. This remains untested.  

## Application Procedure
1. **Identify the glyph of the clicked cell** (from the instance's tile definitions).  
2. **Check the cell's current value** (0 or 1).  
3. [reuse skill: cell-toggle | when: cell is clicked | provides: base value inversion]  
4. **Ignore neighboring cells** for all glyphs in this instance (no evidence of secondary effects).  

**Uncertainty Notes:**  
- The toggle rule for g2 is inferred from a single example. Further testing is required to confirm behavior when a g2 cell is 1.  
- The rules for g1 and g3 are supported by multiple observations, but their behavior on 1s (for g1) and 1s (for g2) remains untested.

## Constraints / Guardrails
- Only the clicked cell is modified  
- No neighbor cells are affected  
- Boundary conditions are respected (no wrap-around)  
- Changes are applied simultaneously using original state  
- Ignore neighboring cells for all glyphs in this instance (no evidence of secondary effects)
