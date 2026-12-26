---
name: state-prediction-p02-h10
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with cell toggling
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules to cells after toggling their value using a reusable operation.

## When to Use
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires applying glyph-specific rules after state changes

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. [reuse skill: toggle-cell | when: clicking a cell | provides: toggling value]  
2. **Glyph g1 (Buttons: B, H, I)**:  
   - Clicking a g1 cell toggles its value. The value before the click (0 or 1) does not affect neighboring cells.  
3. **Glyph g2 (Buttons: C, D, E)**:  
   - Clicking a g2 cell toggles its value. The value before the click (0 or 1) does not affect neighboring cells.  
4. **Glyph g3 (Buttons: A, G, I)**:  
   - No evidence of transition rules for g3. Clicking g3 cells may toggle their value or interact with neighbors, but this is untested.  

## Verification
- Confirm the clicked cell's value has flipped via toggle-cell  
- Ensure neighboring cells remain unchanged as per toggle-cell constraints  
- Validate that glyph-specific rules are applied to the updated state  

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)  
- No cascading or chained interactions  
- Only the clicked cell is modified by toggle-cell  

## Output
- The clicked cell's value is inverted (0 ↔ 1) via toggle-cell  
- Glyph-specific rules are applied to the updated state  
- All other cells remain in their original state
