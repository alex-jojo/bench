---
name: state-prediction-p11-h16
description: |
  Skill Output with base-cell-flip reuse for g1 and g3
---

# State Prediction P11 H16

## Purpose  
Implement glyph-specific click rules with delegation to base-cell-flip for universal flip operations.

## When to Use  
When processing clicks on cells with glyphs g1, g2, or g3, applying distinct neighbor rules for g2 and universal flip for g1/g3.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  
- The board state for neighbor validation.

## Workflow  
1. **For g1**:  
   [reuse skill: base-cell-flip | when: g1 | provides: flip-only operation]  
   - Delegates to base-cell-flip for universal cell flip.  

2. **For g2**:  
   [reuse skill: base-cell-flip | when: g2 | provides: flip-only operation]  
   - Delegates to base-cell-flip for universal cell flip.  
   - Flip all adjacent neighbors (up, down, left, right).  
   - Boundary cells are unaffected.  

3. **For g3**:  
   [reuse skill: base-cell-flip | when: g3 | provides: flip-only operation]  
   - Delegates to base-cell-flip for universal cell flip.  

## Verification  
- Confirm clicked cell value toggles (0 ↔ 1) for g1/g3.  
- Verify g2 cells flip themselves and all adjacent neighbors.  
- Ensure boundary cells remain unchanged.  

## Constraints / Guardrails  
- base-cell-flip applies only to g1 and g3.  
- g2 rules override base-cell-flip for neighbor flipping.  
- Boundary cells have no neighbors and are unaffected.  

## Output  
- g1/g3: Clicked cell flips (0 ↔ 1), no neighbors changed.  
- g2: Clicked cell and all adjacent neighbors flip.  
- Boundary cells remain unchanged.
