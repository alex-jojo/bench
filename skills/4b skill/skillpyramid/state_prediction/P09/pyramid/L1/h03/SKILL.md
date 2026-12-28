---
name: state-prediction-p09-h03
description: |
  Flips the clicked cell's value with specialized neighbor modifications based on glyph
---

# State Prediction with Glyph-Specific Transitions

## Purpose  
Applies glyph-specific rules to flip a clicked cell's value, with varying neighbor modifications based on the glyph type.

## When to Use  
- When a cell is clicked and the goal is to apply glyph-specific transition rules.  
- As a specialized implementation of the base cell-flip operation with neighbor effects.

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- The original board state for simultaneous updates.

## Workflow  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. [reuse skill: cell-flip-base | when: clicking a cell | provides: flip the clicked cell]  
4. **Apply glyph-specific neighbor modifications**:  
   - **g1**: If original value was 1, flip right and down neighbors.  
   - **g2**: If original value was 1, flip up and left neighbors.  
   - **g3**: No neighbor modifications.  
5. **Clip at boundaries** and apply changes **simultaneously** using the original board state.

## Verification  
- Confirm the clicked cell's value has been flipped (0→1 or 1→0).  
- Verify neighbor modifications match the glyph-specific rules.  
- Ensure no out-of-bounds cells are modified.

## Constraints / Guardrails  
- Neighbor modifications only apply when the glyph's rules specify them.  
- Applies to all glyphs (g1, g2, g3) with varying neighbor effects.  
- Assumes the clicked cell is within bounds and has valid neighbors.  

## Output  
The clicked cell's value is flipped with glyph-specific neighbor modifications, applied simultaneously to the original board state.
