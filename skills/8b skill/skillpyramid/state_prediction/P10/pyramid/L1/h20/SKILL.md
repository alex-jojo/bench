---
name: state-prediction-p10-h20
description: |
  Skill for P10: Transition Rules for Glyphs g1, g2, g3 using toggle-clicked-cell
---

# Skill for P10: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable toggle operation for clicked cells.

## When to Use
- When handling transition rules for glyphs g1, g2, and g3 in the P10 board
- As a task-specific wrapper for the foundational toggle-clicked-cell operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. [reuse skill: toggle-clicked-cell | when: glyph identified | provides: cell toggle]
2. Identify the clicked cell's glyph (g1, g2, or g3)
3. Apply boundary handling for edge cells (A, D, G, I) with fewer neighbors
4. Ensure no neighboring cells are modified during the toggle

## Verification
- Confirm the clicked cell's value has been inverted
- Validate that boundary cells maintain correct neighbor counts
- Ensure no unintended modifications to neighboring cells

## Constraints / Guardrails
- Only uses the toggle-clicked-cell skill for value inversion
- Maintains glyph-specific boundary handling rules
- Does not alter neighboring cells under any circumstances

## Output
The updated board state with the clicked cell's value toggled, preserving neighbor states and boundary conditions
