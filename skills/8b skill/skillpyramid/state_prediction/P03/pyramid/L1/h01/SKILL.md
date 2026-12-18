---
name: state-prediction-p03-h01
description: |
  Skill for P03: Transition Rules for Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using the [reuse skill: toggle-cell | when: cell toggle required | provides: basic flip operation] operation as the atomic toggle mechanism, with additional neighbor interactions for g2 and g3.

## When to Use
When resolving state transitions for glyphs g1, g2, or g3 in a 3x3 grid, using the shared toggle-cell operation for core flipping logic.

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 board
- The original board state for simultaneous updates

## Workflow
1. **For g1:**  
   [reuse skill: toggle-cell | when: clicked g1 cell | provides: cell toggle]  
   *Evidence:* Clicking I (g1, value 1) → I flips to 0.  

2. **For g2:**  
   - If the clicked cell is 0:  
     [reuse skill: toggle-cell | when: clicked g2 cell with value 0 | provides: cell toggle], then flip the cell two rows below (diagonally down-right).  
     *Evidence:* Clicking C (g2, value 0) → C flips to 1 and I flips to 0.  
   - If the clicked cell is 1: [reuse skill: toggle-cell | when: clicked g2 cell with value 1 | provides: cell toggle] (no neighbor effects).  

3. **For g3:**  
   - If the clicked cell is 1: [reuse skill: toggle-cell | when: clicked g3 cell with value 1 | provides: cell toggle].  
     *Evidence:* Clicking E (g3, value 1) → E flips to 0.  
   - If the clicked cell is 0: [reuse skill: toggle-cell | when: clicked g3 cell with value 0 | provides: cell toggle], then flip the cell to the right (if within bounds).  
     *Evidence:* Clicking D (g3, value 0) → D flips to 1 and E flips to 0.  

## Verification
Confirm:  
- The clicked cell's value is toggled via [reuse skill: toggle-cell].  
- Additional neighbor flips (for g2/g3) match the original board state.  
- All changes are applied simultaneously using the original state.  

## Constraints / Guardrails
- Only affects the clicked cell and explicitly specified neighbors.  
- Neighbor flips follow exact positional rules (down-right for g2, right for g3).  
- No chained interactions or delayed effects.  

## Output
The board state after applying glyph-specific rules with the shared toggle-cell operation.
