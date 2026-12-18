---
name: state-prediction-p06-h08
description: |
  Skill for Transition Rules of Glyphs g1, g2, and g3 with Reused Cell Flipping Logic
---

# Skill for Transition Rules of Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific transition rules by reusing a shared cell-flipping operation with value-dependent neighbor interactions.

## When to Use
- When handling glyph-specific transition rules for g1, g2, or g3.
- When the clicked cell's value (0/1) and glyph type are known.
- When neighbor interactions depend on glyph and value combinations.

## Inputs / Expected Context
- Glyph of the clicked cell (g1, g2, g3).
- Original value of the clicked cell (0 or 1).
- Original board state for simultaneous updates.
- Neighbor positions relative to the clicked cell.

## Workflow
1. **Identify Glyph and Value**: Determine the glyph (g1, g2, g3) and original value (0/1) of the clicked cell.
2. **Delegate to Shared Operation**:
   ```text
   [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph and value known | provides: value-based neighbor flipping]
   ```
3. **Simultaneous Updates**: Apply all changes based on the original board state before the click.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate neighbor interactions match glyph-specific rules.
- Ensure boundary conditions are handled correctly.

## Constraints / Guardrails
- Requires the original board state for accurate updates.
- Glyph-specific rules are abstracted into the reused skill.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- Updated board state with cell and neighbor modifications based on glyph and value rules.
