---
name: state-prediction-p02-h07
description: |
  Skill for Glyph-Specific Toggle Operations using shared toggle-cell
---

# Skill for Glyph-Specific Toggle Operations

## Purpose
Apply glyph-specific toggle operations by delegating the core cell toggle to the shared `toggle-cell` skill, while maintaining glyph identity for downstream rules.

## When to Use
- When handling glyph transitions (g1/g2/g3) that require value inversion
- When the task requires distinguishing glyph types while applying standard toggles

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, or g3) of the clicked cell
2. **Check State**: Note the cell's value (0 or 1) before the click
3. [reuse skill: toggle-cell | when: cell toggle needed | provides: value inversion]
4. **Boundary Handling**: No neighbor toggles observed in the trajectory; assume no boundary-specific effects

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighboring cells remain unchanged
- Validate that all updates occur simultaneously
- Verify glyph identity is preserved for downstream rules

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell is modified
- Glyph type must be preserved for subsequent rules

## Output
- The clicked cell's value is inverted (0 ↔ 1)
- All other cells remain in their original state
- Glyph type remains unchanged for downstream processing
