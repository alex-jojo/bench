---
name: state-prediction-p03-h14
description: |
  Applies transition rules for glyphs g1, g2, and g3 using the toggle-cell operation
---

# Skill for Transition Rules in Instance P03

## Purpose
Applies glyph-specific transition rules for instance P03 using the toggle-cell operation for cell flipping and neighbor interactions.

## When to Use
When applying glyph-based transition rules for instance P03, where cell values and neighbor interactions determine state updates.

## Inputs / Expected Context
- Current board state with cell values (0/1)
- Glyph type of the clicked cell (g1, g2, or g3)
- Position of the clicked cell on the 3x3 grid

## Workflow
1. **For g1:**  
   - [reuse skill: toggle-cell | when: cell toggle required | provides: toggle cell]  
   - Flip right and down neighbors using neighbor_table_00_01_10_11 based on original clicked value and neighbor values  

2. **For g2:**  
   - [reuse skill: toggle-cell | when: cell toggle required | provides: toggle cell]  
   - Flip left and up neighbors using neighbor_table_00_01_10_11 based on original clicked value and neighbor values  

3. **For g3:**  
   - No rules can be applied based on the given trajectory. Further observations are needed.

## Verification
Confirm cell value changes match the original board state and neighbor interaction rules. Validate that only the clicked cell is toggled by [reuse skill: toggle-cell] and neighbors are updated according to glyph-specific rules.

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors as defined by glyph rules.
- Neighbor interactions are applied simultaneously using the original board state.
- g3 rules require additional data for validation.

## Output
Updated board state with toggled cell and neighbor values based on glyph-specific rules.
