---
name: state-prediction-p01-h19
description: |
  Skill for Board Transition Rules with cell toggle reuse
---

# Skill for Board Transition Rules

## Purpose
Apply glyph-specific transition rules by reusing a shared cell toggle operation for state prediction.

## When to Use
When predicting board transitions based on glyph-specific rules that require toggling a cell's value without neighbor effects.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current state (0 or 1)
- Original board state for simultaneous updates

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's current value** (0 or 1) before the click.  
3. [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggle value without neighbor effects]  
4. **Apply glyph-specific neighbor logic** based on observed patterns (e.g., g1/g2 toggling on 0, g3 toggling on 1).  

## Verification
Confirm the clicked cell's value has flipped (0 ↔ 1) while neighbor interactions follow glyph-specific rules.

## Constraints / Guardrails
- **Glyph-specific neighbor logic**: Retains distinct workflows for g1/g2/g3 as observed in the trajectory.  
- **State independence**: The toggle applies regardless of the cell's initial value (0 or 1).  
- **Boundary behavior**: No edge case handling is included, as the trajectory does not cover boundary interactions.  

## Output
The clicked cell's value is inverted (0 ↔ 1) with glyph-specific neighbor adjustments applied.
