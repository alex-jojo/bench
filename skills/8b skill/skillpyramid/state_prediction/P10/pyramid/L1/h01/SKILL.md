---
name: state-prediction-p10-h01
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with toggle reuse
---

### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule:** Clicking a g1 cell flips itself via toggle operation.  
**Evidence:**  
- **Step 2:** Clicking I (g3) caused H (g1) to flip from 0 to 1.  
- **Step 4:** Clicking I (g3) caused H (g1) to flip from 1 to 0.  
**Unresolved:** No direct clicks on g1 cells (B, D, H) were observed. The behavior of g1 cells may depend on neighboring interactions not fully captured in the trajectory.  

---

#### **Glyph g2**  
**Rule:** Clicking a g2 cell flips itself via toggle operation.  
**Evidence:**  
- **Step 3:** Clicking E (g2) changed it from 1 to 0.  
- **Step 5:** Clicking F (g2) changed it from 1 to 0.  
**Unresolved:** No observed cases where a g2 cell was clicked when its value was 0.  

---

#### **Glyph g3**  
**Rule:** Clicking a g3 cell flips itself via toggle operation and flips its neighbor H (left neighbor) if the original value of the clicked cell is 0.  
**Evidence:**  
- **Step 2:** Clicking I (g3, 0) flipped I to 1 and H (0 → 1).  
- **Step 4:** Clicking I (g3, 1) flipped I to 0 and H (1 → 0).  
**Unresolved:**  
- **Step 1:** Clicking I (g3, 1) only flipped I, not H. This contradicts the rule, suggesting potential boundary effects or unobserved neighbor interactions.  
- **Step 4:** H flipped from 1 to 0, implying a flip regardless of clicked cell value, but this may be due to overlapping rules or unaccounted neighbor dependencies.  

---

### Application Procedure  
1. **For g1:**  
   [reuse skill: toggle-clicked-cell | when: g1 cell clicked | provides: cell toggle]  
   Flip the clicked cell.  
2. **For g2:**  
   [reuse skill: toggle-clicked-cell | when: g2 cell clicked | provides: cell toggle]  
   Flip the clicked cell.  
3. **For g3:**  
   [reuse skill: toggle-clicked-cell | when: g3 cell clicked | provides: cell toggle]  
   Flip the clicked cell.  
   - If the clicked cell was 0, flip its left neighbor (H).  
   - If the clicked cell was 1, flip its left neighbor (H).  
   *Note: Step 1’s inconsistency suggests potential boundary rules or unobserved neighbor interactions.*  

### Uncertainties  
- **g3 Rule Ambiguity:** Step 1’s lack of H flip contradicts the inferred rule, possibly due to boundary clipping or untested scenarios.  
- **g1 Rule:** No direct evidence; behavior may depend on unobserved interactions.  
- **g2 Rule:** Untested for 0-value clicks.  

This skill applies to the given trajectory and may require adjustments for boards with different configurations.
