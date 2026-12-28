---
name: state-prediction-p03-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define state-transition rules for glyphs g1, g2, and g3, including neighbor interactions.

## When to Use
- When applying glyph-specific state transitions on a 3x3 board.
- For skills requiring consistent neighbor effect logic across glyphs.

## Inputs / Expected Context
- Clicked cell's original state (0 or 1).
- Cell's glyph (g1, g2, or g3).
- Neighbor states (0 or 1) for affected cells.

## Workflow
1. Identify the clicked cell's original state (0 or 1).
2. For each neighbor, determine (clicked, neighbor) pair.
3. [reuse skill: cell-value-flip | when: clicked cell | provides: flipped value]
4. Apply neighbor_table based on glyph type:
   - g1: 00→0, 01→1, 10→1, 11→0
   - g2: 00→0, 01→1, 10→1, 11→1
   - g3: 00→0, 01→1, 10→0, 11→1

## Verification
- Confirm clicked cell value has flipped (0↔1).
- Validate neighbor states match expected transformations per glyph rules.

## Constraints / Guardrails
- Applies to 3x3 boards only.
- Neighbors are clipped at boundaries.
- No chained clicks or additional effects.
- Assumes valid board state before transition.

## Output
Updated board state with flipped clicked cell and transformed neighbors per glyph rules
