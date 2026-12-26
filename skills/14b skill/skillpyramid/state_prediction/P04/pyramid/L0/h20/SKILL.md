---
name: state-prediction-p04-h20
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1 (Buttons D, G, I)
- **Rule**: Clicking a g1 button flips **only the clicked cell** regardless of its original value (0 or 1).  
- **Evidence**:  
  - Step 1: Clicked D (g1, original 0) → flipped to 1.  
  - Step 4: Clicked I (g1, original 1) → flipped to 0.  
  - Step 5: Clicked D (g1, original 0) → flipped to 1.  
- **Application**: When a g1 button is clicked, flip its own value (0→1 or 1→0). No neighbors are affected.

## Glyph g2 (Buttons B, F, H)
- **Rule**:  
  - If the clicked g2 button is **0**, flip **itself and its right neighbor** (if in bounds).  
  - If the clicked g2 button is **1**, the effect is **unknown** (no observed instances).  
- **Evidence**:  
  - Step 6: Clicked B (g2, original 0) → flipped B (0→1) and right neighbor C (1→0).  
  - Step 7: Clicked F (g2, original 0) → flipped F (0→1) (no right neighbor to affect).  
- **Application**: When a g2 button is clicked:  
  - If original value is 0, flip self and right neighbor (if exists).  
  - If original value is 1, **no rule established** from observations.

## Glyph g3 (Buttons A, C, E)
- **Rule**:  
  - If the clicked g3 button is **1**, flip **itself and the cell above** (if in bounds).  
  - If the clicked g3 button is **0**, the effect is **unknown** (no observed instances).  
- **Evidence**:  
  - Step 3: Clicked E (g3, original 1) → flipped E (1→0) and cell above D (1→0).  
- **Application**: When a g3 button is clicked:  
  - If original value is 1, flip self and cell above (if exists).  
  - If original value is 0, **no rule established** from observations.

## Unresolved Cases
- **g2 (1)**: No observed clicks on g2 buttons with original value 1.  
- **g3 (0)**: No observed clicks on g3 buttons with original value 0.  
- **Boundary Handling**: For g2 and g3, effects are clipped at board boundaries (e.g., rightmost column for g2, top row for g3).  

This skill applies to any board with glyphs g1, g2, and g3, using the inferred rules and clipping at boundaries. Unresolved cases require further observations.
