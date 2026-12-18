---
name: state-prediction-p10-h15
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Handles transition rules for glyphs g1, g2, and g3 by reusing a foundational toggle operation for clicked cells.

## When to Use
- When applying glyph-specific transition rules in state prediction tasks
- As a specialized skill for grid-based state transformation with neighbor interactions

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click
- Reuse of toggle-clicked-cell for core cell inversion

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell.
2. **Check Value**: Note the original value (0 or 1) of the clicked cell.
3. **Apply Rule**:
   - **g1**:  
     [reuse skill: toggle-clicked-cell | when: clicking g1 cell | provides: toggle cell]  
     No neighbor changes.
   - **g2**:  
     [reuse skill: toggle-clicked-cell | when: clicking g2 cell | provides: toggle cell]  
     If value is 1: Toggle the cell to the right.  
     If value is 0: Toggle the cell to the left.
   - **g3**:  
     [reuse skill: toggle-clicked-cell | when: clicking g3 cell | provides: toggle cell]  
     Toggle the cell above (if within bounds).

4. **Simultaneous Update**: Apply all changes based on the original board state.

## Verification
- Confirm the clicked cell's value has been inverted
- Ensure neighbor cells are modified according to glyph-specific rules
- Validate boundary conditions for edge cells

## Constraints / Guardrails
- Neighbor interactions are glyph-specific and must follow defined rules
- Reuse of toggle-clicked-cell ensures consistent cell inversion
- Boundary cells ignore non-existent neighbors

## Output
The updated board state with glyph-specific transformations applied
