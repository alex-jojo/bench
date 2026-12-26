---
name: state-prediction-p08-h14
description: |
  Provisional Skill for Instance P08
---

# Provisional Skill for Instance P08

## Glyph g1 (buttons B, E, I)
**Rule**: Clicking a g1 cell toggles its state (0 ↔ 1).  
**Evidence**:  
- Click E (initial state 1 → 0) in step 1 (H14).  
- Click I (initial state 1 → 0) in step 5 (H14).  
- Click B (initial state 0 → 1) in step 6 (H14).  
**Application**: [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle cell value]

## Glyph g2 (buttons C, D, G)  
**Rule**: Clicking a g2 cell toggles its state (0 ↔ 1).  
**Evidence**:  
- Click G (initial state 1 → 0) in step 2 (H14).  
- Click C (initial state 1 → 0) in step 3 (H14).  
**Unresolved**: No observations of g2 cells with value 0 being clicked.  
**Application**: [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle cell value]

## Glyph g3 (buttons A, F, H)  
**Rule**: Clicking a g3 cell toggles its state (0 ↔ 1).  
**Evidence**:  
- Click F (initial state 0 → 1) in step 4 (H14).  
- Click A (initial state 0 → 1) in step 7 (H14).  
**Unresolved**: No observations of g3 cells with value 1 being clicked.  
**Application**: [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle cell value]

## Summary  
All glyphs appear to follow a "toggle self" rule based on the observed transitions, implemented via [reuse skill: toggle-cell-value | when: cell clicked | provides: toggle cell value]. However, the absence of examples where a glyph's cell is 0 (for g2) or 1 (for g3) being clicked leaves uncertainty about the full rule. The evidence rules out effects on neighboring cells in this trajectory, but further testing is needed to confirm this.
