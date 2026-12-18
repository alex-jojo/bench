---
name: state-prediction-p03-h08
description: |
  Skill for P03: Transition Rules for Glyphs g1, g2, g3 with cell toggle reuse
---

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable cell toggle operation for P03 tasks.

## When to Use
When handling transition rules for glyphs g1, g2, and g3 in the P03 board configuration.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The board state before any updates

## Workflow
1. [reuse skill: toggle-cell | when: clicking g1/g2/g3 cell | provides: toggle cell]  
2. For **g1**:  
   - If clicked cell was 1, flip the **right neighbor**.  
3. For **g2**:  
   - No neighbor changes.  
4. For **g3**:  
   - No neighbor changes.  

## Verification
Confirm:  
- The clicked cell is toggled (0 ↔ 1) via `toggle-cell`.  
- Additional neighbor flips match the glyph's rule.  

## Constraints / Guardrails
- Neighbor interactions depend on glyph type and clicked value.  
- Edge cells with missing neighbors are handled via board boundaries.  
- All changes apply simultaneously using the original board state.  

## Output
The clicked cell is toggled, with optional neighbor updates based on glyph rules.
