---
name: state-prediction-p11-h12
description: |
  Provisional Skill for Instance P11 with toggling behavior reused
---

# Provisional Skill for Instance P11

## Glyph g1
**Rule**: Clicking a g1 cell toggles its value (0 ↔ 1) **regardless of its state**.  
**Evidence**:  
- **Step 1**: Clicking B (g1, initial value 0) → toggled to 1.  
- **Step 3**: Clicking B (g1, value 1) → toggled to 0.  
- **Step 5**: Clicking F (g1, value 1) → toggled to 0.  
**Application**: [reuse skill: cell-toggle | when: clicked cell is g1 | provides: toggle cell value]. No neighbor changes.  

---

## Glyph g2
**Rule**: Clicking a g2 cell toggles its value **if it is 1** (observed effect). The effect of clicking a 0 is **untested**.  
**Evidence**:  
- **Step 2**: Clicking D (g2, value 1) → toggled to 0.  
**Application**: [reuse skill: cell-toggle | when: clicked cell is g2 and value is 1 | provides: toggle cell value]. No neighbor changes. **Uncertainty**: No evidence for 0 → 1 behavior.  

---

## Glyph g3
**Rule**: Clicking a g3 cell toggles **itself and the cell to its right** (if within bounds). This applies **regardless of the clicked cell’s state**.  
**Evidence**:  
- **Step 4**: Clicking H (g3, value 0) → H toggled to 1, I (right neighbor) toggled to 0.  
- **Step 6**: Clicking H (g3, value 1) → H toggled to 0, I toggled to 1.  
**Application**: [reuse skill: cell-toggle | when: clicked cell is g3 | provides: toggle cell value].  

---

## Workflow
1. Check the current value of the clicked cell (0 or 1).
2. Apply the appropriate reuse reference based on the glyph:
   - For g1: [reuse skill: cell-toggle | when: clicked cell is g1 | provides: toggle cell value]
   - For g2: [reuse skill: cell-toggle | when: clicked cell is g2 and value is 1 | provides: toggle cell value]
   - For g3: [reuse skill: cell-toggle | when: clicked cell is g3 | provides: toggle cell value]
3. If the clicked cell is g3, toggle the cell to its right (if within bounds).

## Verification
- Confirm that only the clicked cell's value has changed (except for g3, which also toggles the right neighbor).
- Verify that the new value is the inverse of the original value (0 ↔ 1) for the clicked cell.
- For g3, ensure the right neighbor is toggled if within bounds.

## Constraints / Guardrails
- Do not modify neighboring cells unless the clicked cell is g3 and the neighbor is within bounds.
- Do not trigger chained clicks or additional operations.
- Boundary clipping: Only modify cells within the 3×3 grid.

## Output
The clicked cell's value is toggled (0 ↔ 1), and if the clicked cell is g3, the cell to its right is also toggled (if within bounds).
