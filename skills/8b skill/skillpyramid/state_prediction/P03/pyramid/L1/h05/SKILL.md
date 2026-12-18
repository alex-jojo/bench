---
name: state-prediction-p03-h05
description: |
  Skill for Instance P03 using toggle-cell for atomic operations
---

# Skill for Instance P03

## Purpose
Applies glyph-specific rules using the toggle-cell atomic operation to flip cell values based on glyph type.

## When to Use
[reuse skill: toggle-cell | when: cell toggle required | provides: basic flip operation]  
When a cell is clicked and requires a basic toggle operation for any glyph (g1, g2, g3), with no neighbor interactions.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board
- The glyph type (g1, g2, or g3) of the clicked button

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Trigger Toggle**: Invoke [reuse skill: toggle-cell | when: toggle cell | provides: cell toggle] for the clicked cell.  
3. **Preserve Neighbors**: No changes occur to neighboring cells.  
4. **Simultaneous Update**: Apply all changes based on the original board state before the click.

## Verification
Confirm the clicked cell's value has been inverted using the original board state. No neighbor changes should occur.

## Constraints / Guardrails
- Only affects the clicked cell.  
- No neighbor interactions are applied.  
- Applies simultaneously with other cell updates using the original board state.  
- Glyph-specific rules are abstracted into the toggle-cell skill.

## Output
The clicked cell's value is flipped (0 ↔ 1) according to the glyph's rule, with no neighbor modifications.
