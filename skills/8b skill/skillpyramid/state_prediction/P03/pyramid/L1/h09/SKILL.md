---
name: state-prediction-p03-h09
description: |
  Applies glyph-specific transition rules using a reusable toggle-cell operation for clicked cells
---

# Skill for P03: Button Transition Rules

## Purpose
Applies glyph-specific transition rules using a reusable toggle-cell operation for clicked cells.

## When to Use
When handling button clicks in the P03 task with varying glyph behaviors. Uses a shared toggle operation for all glyphs.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board
- The glyph type (g1, g2, or g3)

## Workflow
1. Identify the clicked cell's glyph and value from the original board state.
2. [reuse skill: toggle-cell | when: cell clicked | provides: basic toggle operation]
3. For **g1** cells:
   - Flip the right neighbor (if within bounds) using the original board state.
4. For **g2** and **g3** cells:
   - No additional neighbor operations required.

## Verification
Confirm the clicked cell's value was toggled via [reuse skill: toggle-cell], and verify any glyph-specific neighbor modifications using the original board state.

## Constraints / Guardrails
- Only affects the clicked cell and its explicitly defined neighbors.
- Applies simultaneously with other cell updates using the original board state.
- Neighbor operations depend on glyph-specific rules.

## Output
The clicked cell's value is toggled (0 ↔ 1), with optional neighbor modifications per glyph rules.
