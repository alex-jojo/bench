---
name: state-prediction-p09-h15
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base cell flip
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies glyph-specific state transitions, delegating core cell flips to a base skill.

## When to Use  
- When a cell is clicked and the goal is to apply glyph-specific state transitions.  
- As a specialized implementation built on a foundational cell-flip operation.

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. Check the clicked cell's original value (0 or 1).  
   - **g1**: [reuse skill: cell-flip-base | when: clicking g1 | provides: flip cell]. No neighbors change.  
   - **g2**: [reuse skill: cell-flip-base | when: clicking g2 | provides: flip cell]. If the left neighbor is 0, flip it; if the right neighbor is 1, leave it unchanged.  
   - **g3**: [reuse skill: cell-flip-base | when: clicking g3 | provides: flip cell]. No neighbors change.  
3. Apply changes simultaneously using the original board state.  
4. Clip at boundaries and ignore out-of-bounds neighbors.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0) via the base skill.  
- Ensure neighbor modifications align with glyph-specific rules (e.g., g2's neighbor logic).  
- Validate all changes are applied using the original board state.  

## Constraints / Guardrails  
- Delegates core cell-flip operation to `cell-flip-base`.  
- Applies glyph-specific neighbor rules on top of the base flip.  
- Assumes the clicked cell is within bounds and has valid neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0) via the base skill, with glyph-specific neighbor modifications applied as defined.
