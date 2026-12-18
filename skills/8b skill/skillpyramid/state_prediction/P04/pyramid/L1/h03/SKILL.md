---
name: state-prediction-p04-h03
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with flipped cell reuse
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a reusable cell-flip operation for all glyphs.

## When to Use
When handling transition rules for glyphs g1, g2, or g3, where cell flipping is a shared operation.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's original value (0 or 1)
- The cell's position on the board

## Workflow
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **[reuse skill: flip-cell-value | when: cell flip | provides: toggled value]** to flip the clicked cell.  
4. **Apply glyph-specific neighbor rules based on original clicked value:**  
   - **For g1**: No neighbor interaction.  
   - **For g2**:  
     - If clicked value is 1: Flip right neighbor.  
     - If clicked value is 0: No neighbor interaction.  
   - **For g3**:  
     - If clicked value is 1: Flip left neighbor.  
     - If clicked value is 0: Flip left and right neighbors.  
5. **Clip at boundaries**: Ignore non-existent neighbors.  

## Verification
Confirm the clicked cell is flipped and neighbors are updated according to glyph-specific rules.

## Constraints / Guardrails
- Relies on `flip-cell-value` for core cell flipping.  
- Neighbor rules are glyph-specific and must be applied after cell flip.  
- Applies to all glyph types (g1, g2, g3).  

## Output
The clicked cell's value is toggled, and neighbors are updated per glyph rules.
