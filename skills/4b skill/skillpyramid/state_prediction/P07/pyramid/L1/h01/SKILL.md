---
name: state-prediction-p07-h01
description: |
  Skill Output
---

# Base Cell Flip Integration

## Purpose  
Applies the base-cell-flip skill for glyph-specific toggling, with additional rules for glyph g3.

## When to Use  
When clicking cells with glyph g1 or g3, and the cell's state needs to be toggled. For g3, the left neighbor is flipped if its original state is 0.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Left neighbor's original value (for g3).  

## Workflow  
1. **For g1**:  
   - [reuse skill: base-cell-flip | when: clicking g1 | provides: flip cell].  
   - Example: Clicking **G (g1)** changes G from 1 to 0.  

2. **For g3**:  
   - [reuse skill: base-cell-flip | when: clicking g3 | provides: flip cell].  
   - Check the left neighbor (A) and flip it if its original state is 0.  
   - Example: Clicking **B (g3)** changes B from 1 to 0, and A from 0 to 1.  

3. **For g2**:  
   - No rules can be determined from the given trajectory. Further observations are required to infer behavior.  

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified for g1. For g3, verify the left neighbor flips if its original state is 0.  

## Constraints / Guardrails  
- Applies to g1 and g3.  
- No neighbor interactions for g1.  
- For g3, only affects left neighbor if it is 0.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors for g1. For g3, left neighbor is flipped if its original state is 0.
