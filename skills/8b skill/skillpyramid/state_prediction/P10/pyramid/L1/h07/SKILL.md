---
name: state-prediction-p10-h07
description: |
  Skill for P10: Transition Rules for g1, g2, g3 with base toggle reuse
---

# Skill for P10: Transition Rules for g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable base toggle operation for clicked cells.

## When to Use
- When handling transition rules for g1, g2, or g3 glyphs
- As a specialized skill that delegates base toggle operations to a shared skill

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. Identify the clicked cell's glyph
2. Determine the clicked cell's value before the click
3. [reuse skill: toggle-clicked-cell | when: glyph is g1/g2/g3 | provides: base toggle]
4. For g3: Check if a left neighbor exists (if within bounds)
5. If left neighbor exists, apply its specific neighbor update rule
6. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has been inverted
- Ensure neighbor updates follow glyph-specific rules
- Validate no unintended side effects from reused operations

## Constraints / Guardrails
- Reuses toggle-clicked-cell for base operations
- Maintains glyph-specific neighbor rules for g3
- Applies changes simultaneously using original state
- Handles boundary conditions through explicit checks

## Output
The updated board state with glyph-specific transitions applied
