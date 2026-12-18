---
name: state-prediction-p10-h05
description: |
  Skill for P10: Toggle Clicked Cell with Glyph-Specific Rules
---

# Skill for P10: Toggle Clicked Cell with Glyph-Specific Rules

## Purpose
Handles toggling of clicked cells based on their glyph (g1/g2/g3) using a shared toggle mechanism.

## When to Use
- When a cell is clicked and its value needs to be inverted, with glyph-specific handling
- As part of a larger task requiring glyph-based rules

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. Identify the clicked cell's glyph
2. [reuse skill: toggle-clicked-cell | when: glyph identified | provides: toggle]
3. Handle boundary cases by ignoring non-existent neighbors
4. Apply the change simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has been inverted
- Ensure no neighboring cells have been modified

## Constraints / Guardrails
- No neighbor interactions are allowed
- Applies to all glyphs (g1/g2/g3) uniformly
- Boundary cells are handled by ignoring non-existent neighbors

## Output
The updated board state with the clicked cell's value toggled
