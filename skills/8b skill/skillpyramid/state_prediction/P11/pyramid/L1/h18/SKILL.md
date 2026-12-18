---
name: state-prediction-p11-h18
description: |
  Applies glyph-specific transition rules using the core toggle operation for g1, g2, and g3 glyphs
---

# Board Transition Rules with Core Toggle Operation

## Purpose
Executes glyph-specific cell transitions by reusing the core toggle operation for g1, g2, and g3 glyphs, handling cell flips and neighbor interactions.

## When to Use
- When predicting board state changes after clicking a cell with glyph g1, g2, or g3
- After identifying the clicked cell's glyph and original value

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- The `toggle-clicked-cell` skill for base toggle operation

## Workflow
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, or g3).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the rule** for the glyph and value:  
   - For **g1**:  
     [reuse skill: toggle-clicked-cell | when: clicked cell is 0 | provides: core toggle]  
     and flip the cell directly below it (if 0) or left (if 1).  
   - For **g2**:  
     [reuse skill: toggle-clicked-cell | when: clicked cell is 0 | provides: core toggle]  
     and flip the cell diagonally down-left (if 0) or up-right (if 1).  
   - For **g3**: Rule unknown; no action can be determined.  
4. **Simultaneously update all affected cells** using the original board state.  

## Verification
- Confirm the clicked cell's value has flipped via `toggle-clicked-cell`.  
- Ensure neighbor flips match glyph-specific rules (e.g., below/left for g1, down-left/up-right for g2).  
- Validate no unintended changes to untargeted cells.  

## Constraints / Guardrails
- Neighbor interactions are limited to glyph-specific rules.  
- Boundary conditions (e.g., corner cells) ignore non-existent neighbors.  
- `toggle-clicked-cell` must be used as the base operation for all flips.  

## Output
- The clicked cell's value is toggled via `toggle-clicked-cell`.  
- Neighboring cells are flipped according to glyph-specific rules.  
- All updates are applied simultaneously using the original board state.
