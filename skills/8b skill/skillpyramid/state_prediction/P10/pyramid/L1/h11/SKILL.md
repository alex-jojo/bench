---
name: state-prediction-p10-h11
description: |
  Skill for Transition Rules in Instance P10 with Toggle Reuse
---

# Skill for Transition Rules in Instance P10

## Purpose
Applies glyph-specific transition rules for instance P10 using a reusable toggle operation.

## When to Use
- When handling state transitions for buttons in instance P10
- As a specialized skill for glyph-based rules with boundary handling

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click
- The clicked cell's neighbors' values

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Check Value**: Note the clicked cell's original value (0 or 1).  
3. **Count Neighbors**: Count the number of neighboring cells with value 1 (neighbors are defined as adjacent cells, including diagonals if applicable).  
4. **Apply Glyph-Specific Rule**:  
   - **g1**: [reuse skill: toggle-clicked-cell | when: value=1 and even neighbor 1s | provides: cell toggle]  
   - **g2**: [reuse skill: toggle-clicked-cell | when: value=0 and odd neighbor 1s | provides: cell toggle]  
   - **g3**: [reuse skill: toggle-clicked-cell | when: value=0 and odd neighbor 1s | provides: cell toggle]  
5. **Simultaneous Update**: Apply changes to all affected cells using the original board state.  

## Verification
- Confirm the clicked cell's value has been toggled according to glyph-specific conditions
- Ensure no neighboring cells have been modified
- Validate boundary handling for edge cells

## Constraints / Guardrails
- Only applies to the clicked cell
- Neighbor counts must be calculated from original board state
- Boundary cells ignore non-existent neighbors
- Glyph-specific conditions must be explicitly met for toggle to occur

## Output
The updated board state with the clicked cell's value toggled according to glyph rules
