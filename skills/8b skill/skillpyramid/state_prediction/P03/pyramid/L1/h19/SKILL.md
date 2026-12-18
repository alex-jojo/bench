---
name: state-prediction-p03-h19
description: |
  Skill for P03: Transition Rules for Glyphs g1, g2, g3 with toggle-cell reuse
---

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable toggle-cell operation for clicked cells, with neighbor interactions based on glyph type.

## When to Use
When handling transition rules for glyphs g1, g2, and g3 in the P03 instance, where toggling and neighbor effects depend on the clicked cell's value and glyph.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the clicked cell's value** before the click.  
3. **Apply the rule** based on the glyph and value:  
   - For **g1**:  
     - If the cell is **1**, [reuse skill: toggle-cell | when: clicked cell is 1 | provides: toggle cell] and [reuse skill: toggle-cell | when: right neighbor | provides: toggle cell].  
     - If the cell is **0**, no action occurs.  
   - For **g2**:  
     - If the cell is **0**, [reuse skill: toggle-cell | when: clicked cell is 0 | provides: toggle cell].  
     - If the cell is **1**, no action occurs.  
   - For **g3**:  
     - If the cell is **1**, [reuse skill: toggle-cell | when: clicked cell is 1 | provides: toggle cell].  
     - If the cell is **0**, no action occurs.  
4. **Simultaneously update** all affected cells using the original board state.  

## Verification
Confirm that:  
- The clicked cell's value is toggled as per the glyph's rule.  
- Neighbor interactions (e.g., right neighbor for g1) are toggled if specified.  
- All changes use the original board state for simultaneous updates.  

## Constraints / Guardrails
- Only affects the clicked cell and specified neighbors.  
- Neighbor interactions are glyph-specific and conditional on the clicked cell's value.  
- Applies simultaneously with other cell updates using the original board state.  

## Output
The clicked cell and its specified neighbors are updated according to the glyph's rule, using the reusable toggle-cell operation.
