---
name: state-prediction-p11-h09
description: |
  Skill Output
---

### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: Clicking a g1 cell flips its state (0 → 1 or 1 → 0). Neighbors are unaffected.  
- **g2**: Clicking a g2 cell flips its state (0 → 1 or 1 → 0). Neighbors are unaffected.  
- **g3**: Clicking a g3 cell flips its state (0 → 1 or 1 → 0). Neighbors are unaffected.  

**Applicability and Evidence:**  
- **g1**:  
  - **Step 2**: Clicking B (g1, 1 → 0).  
  - **Step 3**: Clicking G (g1, 0 → 1).  
  - **Step 6**: Clicking B (g1, 0 → 1).  
  - **Conclusion**: g1 always flips the clicked cell, with no neighbor changes.  

- **g2**:  
  - **Step 4**: Clicking E (g2, 0 → 1).  
  - **Conclusion**: g2 flips the clicked cell, with no neighbor changes.  

- **g3**:  
  - **Step 1**: Clicking I (g3, 1 → 0).  
  - **Step 5**: Clicking H (g3, 0 → 1).  
  - **Conclusion**: g3 flips the clicked cell, with no neighbor changes.  

**Unresolved Cases:**  
- The rules for all glyphs are identical (simple flip), but the problem states that glyphs may have distinct rules. However, the provided trajectory does not show differences in neighbor behavior, so no alternative rules can be inferred.  
- The terminal reward of 0 in the recorded attempt suggests the final state did not match the goal, but this does not clarify glyph-specific rules beyond the observed flip behavior.  

**Application Procedure:**  
1. **Identify the glyph of the target cell** (e.g., "g1", "g2", or "g3").  
2. **Click the cell**; the [reuse skill: base-cell-flip | when: cell clicked | provides: flip operation] is triggered.  
3. **Neighbors remain unchanged** regardless of their original state.  
4. Repeat for other cells as needed, ensuring no chained clicks.  

**Citation:**  
- Trajectory H09 confirms the flip behavior for all glyphs (steps 1, 2, 3, 4, 5, 6).  
- No evidence of neighbor effects or glyph-specific differences in the provided data.

# Base Cell Flip  

## Purpose  
Toggle a clicked cell's value between 0 and 1 independently of its original state.  

## When to Use  
When a cell is clicked and no neighbor-based rules are applicable.  

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph.  
2. Check its original value (0 or 1).  
3. [reuse skill: base-cell-flip | when: cell clicked | provides: flip operation].  
4. Leave all neighboring cells unchanged.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified.  

## Constraints / Guardrails  
- No neighbor cells are affected by the flip.  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to adjacent cells.
