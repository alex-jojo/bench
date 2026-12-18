---
name: state-prediction-p11-h09
description: |
  Applies glyph-specific transition rules using toggle-clicked-cell for state prediction
---

# Board Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules to a 3x3 board using the core "toggle-clicked-cell" operation as the base mechanism.

## When to Use
- When resolving board state transitions for glyphs g1, g2, and g3
- As part of state prediction tasks with defined glyph behavior

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- The original values of neighboring cells

## Workflow
1. **For g1 and g2**:  
   [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: toggles value]  
   - Clicking a g1/g2 cell with value 0 will set it to 1  
   - Clicking a g1/g2 cell with value 1 will set it to 0  

2. **For g3**:  
   [reuse skill: toggle-clicked-cell | when: cell is clicked and value is 0 | provides: toggles value]  
   - Clicking a g3 cell with value 0 will set it to 1  
   - Clicking a g3 cell with value 1 has no effect  

## Verification
- Confirm the clicked cell's value has flipped for g1/g2 or remained unchanged for g3
- Ensure no neighboring cells have been modified
- Validate consistency with recorded trajectories

## Constraints / Guardrails
- No neighbor interactions are allowed unless explicitly defined
- Must use the original board state for all updates
- Applies to all glyphs (g1, g2, g3) as the base operation

## Output
- The clicked cell's value is flipped (0↔1) for g1/g2 or unchanged for g3
- All other cells remain unchanged
