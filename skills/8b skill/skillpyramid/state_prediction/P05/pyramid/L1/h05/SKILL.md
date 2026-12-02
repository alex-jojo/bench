---
name: state-prediction-p05-h05
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with g2-toggle reuse
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3 with reusable g2-toggle operation.

## When to Use
- Clicking cells with glyphs g1, g2, or g3 in the specified board configuration.

## Inputs / Expected Context
- Board state with glyphs g1 (B, F, H), g2 (A, C, G), and g3 (D, E, I).
- Clicked cell identifier and its state (0 or 1) before the click.

## Workflow
1. [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell (A, C, G) in any state (0 or 1) | provides: toggles the state of a g2 cell (0 ↔ 1) without affecting others]
2. For glyph g3 (D, E, I):  
   - If clicked cell is 1, toggle itself and the cell to its right (clipping at boundaries).  
   - If clicked cell is 0, leave all cells unchanged.  
3. For glyph g1 (B, F, H):  
   - Rule remains unresolved; no implemented transitions observed in trajectory.  

## Verification
- Confirm g2 cell state flips as expected.  
- Verify g3 cells follow "toggle self and right cell if 1" rule.  
- Ensure g1 cells show no unintended changes (rule unresolved).  

## Constraints / Guardrails
- Only applicable to specified glyphs and cells.  
- g3 right-cell toggle only occurs if original state was 1.  
- No chained interactions; all changes apply simultaneously.  
- g1 rule remains unimplemented due to lack of observed transitions.  

## Output
- Updated board state with g2 toggles, g3 conditional toggles, and g1 unchanged.
