---
name: state-prediction-p01-h09
description: |
  Skill for Transition Rules of Glyphs g1, g2, and g3 with base toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules using a base toggle operation for g1/g2 cells and handles g3 neighbor interactions. This skill delegates core toggle logic to a reusable component.

## When to Use
- When applying transition rules for glyphs g1, g2, or g3
- After initializing the base toggle operation with [reuse skill: toggle-clicked-cell | when: clicking g1/g2 cell | provides: toggle clicked cell value]

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state for simultaneous updates

## Workflow
1. **Apply base toggle** to the clicked cell using [reuse skill: toggle-clicked-cell | when: clicking g1/g2 cell | provides: toggle clicked cell value]
2. **Process glyph-specific rules**:
   - For **g1**: No additional effects (already handled by base toggle)
   - For **g3**: If clicked cell was 1, flip left neighbor (see separate g3 rule)
   - For **g2**: Rule unknown (no observed clicks in trajectory)
3. **Execute all changes simultaneously** using the original board state

## Verification
- Confirm clicked cell value flipped (0↔1) for g1/g2
- Verify g3 left neighbor flip when clicked cell was 1
- Ensure no other cells changed unless specified by glyph rules

## Constraints / Guardrails
- **Boundary handling**: Cells at edges have no additional constraints
- **No chained effects**: All changes apply simultaneously using original state
- **Glyph specificity**: g3's neighbor rules are handled separately

## Output
- Clicked cell value flipped (0↔1) for g1/g2
- g3 left neighbor flipped if clicked cell was 1
- g2 behavior undefined due to lack of observed clicks
