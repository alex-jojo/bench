---
name: state-prediction-p09-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with delegated cell-flip base operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies specific state transition rules for glyphs g1, g2, and g3, delegating the core cell-flip operation to a base skill.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked and specific neighbor modification rules are required.  
- As a specialized implementation building on a foundational cell-flip operation.

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- The original board state for neighbor calculations.

## Workflow  
1. [reuse skill: cell-flip-base | when: cell clicked | provides: flipped cell value]  
2. For glyph g1:  
   - If the cell was **1** before the click, set all neighbors to **0**.  
   - If the cell was **0** before the click, set all neighbors to **0**.  
3. For glyph g2:  
   - Set all neighbors to **1** regardless of their original state.  
4. For glyph g3:  
   - No confirmed rules; further observations required.

## Verification  
- Confirm the clicked cell's value has been flipped (0→1 or 1→0) via the base skill.  
- Verify neighbor modifications match the glyph-specific rules.  
- Ensure no conflicting operations are applied.

## Constraints / Guardrails  
- Neighbors are only modified according to glyph-specific rules.  
- The base skill's neighbor-unchanged behavior is explicitly overridden by glyph-specific logic.  
- Applies to all glyphs (g1, g2, g3) with varying neighbor effects.  
- Assumes the clicked cell is within bounds and has valid neighbors.

## Output  
The clicked cell's value is flipped (0→1 or 1→0) via the base skill, with neighbor modifications applied according to glyph-specific rules.
