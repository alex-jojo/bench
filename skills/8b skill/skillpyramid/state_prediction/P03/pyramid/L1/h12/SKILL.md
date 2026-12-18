---
name: state-prediction-p03-h12
description: |
  Skill for handling glyph transitions using the toggle-cell atomic operation
---

# Skill for Glyph Transitions with Toggle Operation

## Purpose
Applies the toggle-cell operation to glyphs g1, g2, and g3 based on their clicked state.

## When to Use
[reuse skill: toggle-cell | when: glyph clicked | provides: cell toggle]
When a cell with glyph g1, g2, or g3 is clicked, triggering a state toggle.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The cell's current value (0 or 1)
- The cell's position on the board

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Trigger Toggle**: Use [reuse skill: toggle-cell] to flip the clicked cell's value (0 ↔ 1).  
3. **Preserve State**: Leave all other cells unchanged using the original board state.  

## Verification
Confirm the clicked cell's value has been inverted while maintaining other cells' original states.

## Constraints / Guardrails
- Only affects the clicked cell's value.  
- No neighbor interactions are applied.  
- Applies simultaneously with other cell updates using the original board state.  

## Output
The clicked cell's value is flipped (0 ↔ 1) based on its glyph type.  

## Unresolved Cases
- **Neighbor Effects**: The problem states that glyph rules may depend on the clicked cell's state and neighbors, but no neighbor changes were observed in the provided trajectory. This suggests either:  
  1. Neighbor effects are negligible in this scenario, or  
  2. The trajectory lacks sufficient data to infer neighbor-dependent rules.  
- **Boundary Conditions**: The rules assume no boundary clipping effects, as no edge cells were clicked in the trajectory.
