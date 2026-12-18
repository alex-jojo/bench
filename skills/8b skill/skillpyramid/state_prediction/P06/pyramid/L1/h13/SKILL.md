---
name: state-prediction-p06-h13
description: |
  Skill for Instance P06 with reused cell flipping operation
---

# Skill for Instance P06

## Purpose
Solve the P06 instance using a reusable cell flipping operation with glyph and value-based neighbor interactions.

## When to Use
- When solving the P06 instance with the specified board configuration.
- When the cell's glyph (g1, g2, g3) and value (0/1) are known.
- When neighbor interactions depend on glyph type and cell value.

## Inputs / Expected Context
- The board state with glyphs and values for cells A-I.
- The clicked cell's glyph and value before the click.
- The original board state for simultaneous updates.

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Apply Reused Operation**:
   ```text
   [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph and value known | provides: flip with neighbor interaction]
   ```
4. **Boundary Handling**: Ignore out-of-bounds neighbors.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1) when rules are applied.
- Validate that neighbors are flipped according to glyph and value rules.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Assumes neighbor interactions are defined by glyph-specific rules.
- Requires the original board state for simultaneous updates.
- Does not handle unresolved cases (e.g., g1, g2 value 1).

## Output
- The updated board state with the clicked cell and its neighbors modified according to glyph and value rules, or unresolved cases noted.
