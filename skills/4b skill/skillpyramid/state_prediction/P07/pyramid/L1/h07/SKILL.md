---
name: state-prediction-p07-h07
description: |
  Skill Output with base-cell-flip reuse for glyph toggling
---

# State Prediction P07 H07

## Purpose  
Applies glyph-specific rules for cell toggling, leveraging a shared base operation for consistent cell flips.

## When to Use  
When resolving glyph-based cell interactions (g1/g2/g3) during state prediction tasks.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Left neighbor's original value (for g3).  

## Workflow  
1. **For g1 or g2**:  
   [reuse skill: base-cell-flip | when: clicking g1 or g2 | provides: flip clicked cell]  
   Toggle the clicked cell's value (0 → 1 or 1 → 0).  
   **No neighbors** are altered.  

2. **For g3**:  
   [reuse skill: base-cell-flip | when: clicking g3 | provides: flip clicked cell]  
   Toggle the clicked cell's value (0 → 1 or 1 → 0).  
   **Check the left neighbor**:  
   - If the left neighbor was 0, set it to 1.  
   - If the left neighbor was 1, leave it unchanged.  

## Verification  
- Confirm the clicked cell's value flips (0 ↔ 1) for g1/g2/g3.  
- Ensure no unintended neighbor changes occur for g1/g2.  
- Validate left neighbor flipping for g3 when applicable.  

## Constraints / Guardrails  
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions for g1/g2.  
- For g3, only the left neighbor is modified.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors for g1/g2. For g3, left neighbor is flipped to 1 if it was 0.
