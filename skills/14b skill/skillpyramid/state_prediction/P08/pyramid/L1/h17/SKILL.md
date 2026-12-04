---
name: state-prediction-p08-h17
description: |
  Skill for Instance P08 with reusable cell toggle operation
---

# Skill for Instance P08

## Purpose
Apply glyph-specific rules for toggling cell values and affecting neighbors based on observed patterns in trajectory H17

## When to Use
When executing clicks on a 3x3 grid with glyph-specific behavior patterns (g1, g2, g3) as observed in trajectory H17

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Clicked cell's glyph (g1, g2, or g3)
- Original board state for simultaneous updates

## Workflow
1. Identify the glyph of the clicked cell
2. Check the cell’s value before the click (0 or 1)
3. Apply the rule:
   - **g1 or g3**: 
     [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell value]
   - **g2**: 
     - If the cell was **1**: 
       [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell value]
     - If the cell was **0**: 
       [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell value] 
       and toggle the **cell to the right** (if within bounds)
4. Update all changes simultaneously using the original board state

## Verification
Confirm the clicked cell's value has been flipped (0 becomes 1, 1 becomes 0) and any required neighbor cells have been toggled

## Constraints / Guardrails
- Only affects the clicked cell itself through the reuse reference
- Additional neighbor changes (e.g., g2 toggling right neighbor) are handled separately
- Operates on the original board state before any other changes
- Does not trigger chained operations beyond explicitly defined rules

## Output
The clicked cell's value is inverted (0 ↔ 1) and any required neighbor cells are toggled according to glyph-specific rules
