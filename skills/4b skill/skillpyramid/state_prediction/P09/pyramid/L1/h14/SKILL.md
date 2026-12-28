---
name: state-prediction-p09-h14
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3 with base cell flip
---

# State Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies specific state transition rules for glyphs g1, g2, and g3, leveraging a base cell-flip operation for core toggling.

## When to Use  
- When a cell is clicked and the goal is to apply glyph-specific state transitions.  
- As a specialized implementation of the base cell-flip operation for glyph-specific rules.

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- The glyph's specific transition rules.

## Workflow  
1. Identify the clicked cell's glyph and its original value.  
2. [reuse skill: cell-flip-base | when: cell is clicked | provides: flip value]  
3. Apply glyph-specific neighbor modifications based on the original clicked value and neighbor states.  
   - For **g1**: If clicked cell is 0 → 1; neighbors 1 → 0, 0 → 0.  
   - For **g2**: If clicked cell is 1 → 0; neighbors 0 → 1, 1 → 1.  
   - For **g3**: If clicked cell is 0 → 1; neighbors 0 → 1, 1 → 1.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0) via the base operation.  
- Ensure glyph-specific neighbor modifications are applied as per the rules.  

## Constraints / Guardrails  
- Base cell-flip operation (cell-flip-base) handles core toggling without neighbor changes.  
- Glyph-specific neighbor rules override base behavior for specialized transitions.  
- Assumes the clicked cell is within bounds and has valid neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0) using the base operation, with glyph-specific neighbor modifications applied as per the rules.
