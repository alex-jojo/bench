---
name: state-prediction-p02-h17
description: |
  Apply glyph-specific transition rules using the shared toggle-cell operation for P02 board tasks
---

# Skill for P02: Glyph Transition Rules

## Purpose
Apply glyph-specific transition rules to cells by reusing the shared toggle-cell operation for g1/g2 glyphs. g3 glyphs remain unaffected.

## When to Use
When processing cell clicks in the P02 board task with glyph-specific rules, after delegating the core toggle operation to a reusable skill.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type of the clicked cell (g1, g2, or g3)

## Workflow
1. [reuse skill: toggle-cell | when: cell clicked | provides: value inversion]
2. For g1/g2 glyphs: Apply the base toggle operation as the core action
3. For g3 glyphs: No applicable rule derived from the provided data
4. Boundary Handling: Clip at board edges; no neighbor effects are explicitly modeled

## Verification
- Confirm the clicked cell's value has changed
- Ensure no neighboring cells were modified
- Validate that g3 glyphs remain unaffected

## Constraints / Guardrails
- No boundary-specific behavior
- No neighbor interactions
- Applies simultaneously to all cells in the board state
- g3 glyphs remain unaffected due to lack of data

## Output
The clicked cell's value is inverted (0↔1) for g1/g2 glyphs, with no changes to other cells. g3 glyphs remain unchanged.
