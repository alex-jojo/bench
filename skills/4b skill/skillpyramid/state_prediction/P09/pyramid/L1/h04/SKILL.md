---
name: state-prediction-p09-h04
description: |
  Predicts board state changes based on glyph-specific rules using cell-flip-base for core toggling
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies glyph-specific state transition rules to predict board changes after a click.

## When to Use  
- When analyzing state transitions for glyphs g1, g2, and g3.  
- As a foundational operation for higher-level skills that require cell toggling.  

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. **Identify the clicked cell's glyph** and its original value (0 or 1).  
2. **Apply the corresponding rule** for the glyph:  
   - **g1**: [reuse skill: cell-flip-base | when: clicked on g1 | provides: flip operation]. No neighbors change.  
   - **g2**: If clicked on 0, flip the cell and set the left neighbor to 1. If clicked on 1, flip the cell only.  
   - **g3**: [reuse skill: cell-flip-base | when: clicked on g3 | provides: flip operation]. No neighbors change.  
3. **Update all cells simultaneously** using the original board state before the click.  

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0) as per glyph rules.  
- Ensure no neighboring cells are modified unless explicitly stated in the glyph's rule.  

## Constraints / Guardrails  
- No neighbor modifications are applied unless specified by the glyph's rule.  
- Applies to all glyphs (g1, g2, g3) regardless of their specific rules.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  

## Output  
The board state is updated according to glyph-specific rules, with cell flips and neighbor modifications applied as defined.
