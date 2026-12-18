---
name: state-prediction-p02-h14
description: |
  Apply glyph-specific transition rules using a reusable cell toggle operation
---

# Skill for Transition Rules in P02

## Purpose
Apply glyph-specific transition rules using a reusable cell toggle operation.

## When to Use
When handling transition rules for P02's glyphs that require both cell toggling and neighbor modifications.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The board state for simultaneous updates

## Workflow
1. **For g1**:  
   - Check if the clicked cell is 0.  
   - [reuse skill: toggle-cell | when: clicked cell is 0 | provides: toggle the cell]  
   - Flip the diagonally down-left neighbor (if within bounds).  

2. **For g2**:  
   - Check if the clicked cell is 1.  
   - [reuse skill: toggle-cell | when: clicked cell is 1 | provides: toggle the cell]  
   - Flip all cells on the board (including the clicked cell).  

3. **For g3**:  
   - Check if the clicked cell is 1.  
   - [reuse skill: toggle-cell | when: clicked cell is 1 | provides: toggle the cell]  
   - No additional neighbor modifications.  

**Note**: Rules apply simultaneously using the original board state. Unresolved cases (e.g., g1 when clicked as 1) require further testing.

## Verification
- Confirm the clicked cell's value has changed via toggle-cell
- Ensure neighbor modifications match glyph-specific rules
- Validate all changes occur simultaneously using original state

## Constraints / Guardrails
- No boundary-specific behavior in toggle-cell
- Neighbor rules must be explicitly defined per glyph
- Applies simultaneously to all cells in the board state

## Output
The clicked cell's value is toggled (0↔1) with glyph-specific neighbor modifications applied as per rules
