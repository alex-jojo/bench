---
name: state-prediction-p12-h03
description: |
  Provisional Skill for Instance P12 with Reused Cell Toggle
---

# Provisional Skill for Instance P12

## Glyph g1
**Evidence:**  
- Clicking F (g1) on value 1 in step 2 flipped F itself (from 1→0).  
- Clicking F (g1) on value 1 in step 5 flipped I (from 1→0).  
- Clicking F (g1) on value 0 (unobserved in this trajectory).  

**Inferred Rule:**  
When clicking a **g1** cell:  
- **If the cell is 1**, it flips **the cell below** (if within bounds) or [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] if no cell below exists.  
- **If the cell is 0**, the effect is untested (no observed 0 clicks for g1 in this trajectory).  

**Uncertainty:**  
The rule for g1 when clicked on 1 appears inconsistent (flips itself in step 2, flips I in step 5). This may be due to position-dependent effects or unobserved conditions. Further data is needed to confirm.

---

## Glyph g2
**Evidence:**  
- Clicking E (g2) on value 0 in step 3 flipped E itself (0→1).  
- Clicking E (g2) on value 0 in step 6 flipped E, B, and D (0→1).  
- Clicking A (g2) on value 1 in step 4 flipped A itself (1→0).  

**Inferred Rule:**  
When clicking a **g2** cell:  
- **If the cell is 0**, it [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] and its immediate neighbors.  
- **If the cell is 1**, it [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] itself.  

**Uncertainty:**  
The step 3 and step 6 results for g2 on value 0 are contradictory. Step 3 flipped only E, while step 6 flipped E, B, and D. This may indicate position-dependent behavior (e.g., center vs. edge) or incomplete data. The rule for g2 on value 0 remains unresolved.

---

## Glyph g3
**Evidence:**  
- Clicking H (g3) on value 0 in step 1 flipped H itself (0→1).  
- No further g3 clicks observed in this trajectory.  

**Inferred Rule:**  
When clicking a **g3** cell:  
- **If the cell is 0**, it [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] itself.  
- **If the cell is 1**, the effect is untested (no observed 1 clicks for g3 in this trajectory).  

**Uncertainty:**  
Only one g3 click (value 0) is observed. No evidence for g3 on value 1.

---

## Application Procedure
1. **Identify the clicked cell's glyph and its value (0 or 1) before the click.**  
2. **Apply the glyph-specific rule for that value:**  
   - **g1:**  
     - Value 1: Flip the cell below (if within bounds) or [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] if no cell below exists.  
     - Value 0: Unobserved.  
   - **g2:**  
     - Value 0: [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] and its immediate neighbors.  
     - Value 1: [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] itself.  
   - **g3:**  
     - Value 0: [reuse skill: cell-toggle | when: cell is clicked | provides: toggle cell's value] itself.  
     - Value 1: Unobserved.  
3. **Clip changes at board boundaries and apply all flips simultaneously using the original board state.**  

**Note:** Rules for g1 and g2 on untested values (0 for g1, 1 for g2) and g3 on value 1 remain unresolved. Further observations are needed to confirm these rules.
