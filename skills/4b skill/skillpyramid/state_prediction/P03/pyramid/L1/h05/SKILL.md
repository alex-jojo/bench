---
name: state-prediction-p03-h05
description: |
  State-transition rules for glyph-based cell flipping with neighbor-specific interactions
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define atomic operations for flipping cell values based on glyph type and neighbor interactions

## When to Use
- When a cell is clicked and its value needs to be toggled
- When neighbor interactions depend on glyph type and click state

## Inputs / Expected Context
- Clicked cell's glyph (g1, g2, or g3)
- Clicked cell's original value (0 or 1)
- Neighbor cells' original values (if applicable)

## Workflow
1. **Identify glyph and value**: Determine the glyph of the clicked cell and its original value.
2. **Apply glyph-specific rule**:
   - **g1**: [reuse skill: cell-value-flip | when: g1 click | provides: value flip]  
     - No neighbors are affected.
   - **g2**: [reuse skill: cell-value-flip | when: g2 click | provides: value flip]  
     - If neighbor is 1 and clicked cell is 1, neighbor becomes 0.
     - If neighbor is 1 and clicked cell is 0, neighbor remains 1.
   - **g3**: [reuse skill: cell-value-flip | when: g3 click | provides: value flip]  
     - No neighbors are affected.
3. **Simultaneous updates**: Apply all changes using the original board state.
4. **Terminal Check**: Compare final board to goal state for reward determination.

## Verification
- Confirm cell value flips (0 ↔ 1) for clicked cells
- Validate neighbor behavior matches glyph-specific rules
- Ensure no unintended changes to non-affected cells

## Constraints / Guardrails
- Applies to all glyphs (g1, g2, g3) uniformly
- Respects board boundaries (no out-of-bounds neighbors)
- Does not handle unobserved neighbor cases for g2
- Assumes clicked cell is within board bounds

## Output
Updated board state with flipped cell values and neighbor modifications as per glyph rules
