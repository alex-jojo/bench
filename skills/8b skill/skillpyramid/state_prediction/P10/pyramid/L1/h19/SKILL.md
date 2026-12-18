---
name: state-prediction-p10-h19
description: |
  Applies glyph-specific toggling by reusing the foundational toggle operation
---

# Skill: Glyph-Specific Cell Toggling

## Purpose
Executes glyph-dependent cell toggling by reusing the base toggle operation for consistent value inversion.

## When to Use
- When a cell with glyph g1/g2/g3 is clicked and requires value inversion
- As a glyph-specific wrapper for the base toggle operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell
2. **Reuse Toggle**: [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: 0↔1 flip]
3. **Boundary Handling**: No explicit neighbor modification required (handled by base toggle rule)

## Verification
- Confirm the clicked cell's value has been inverted
- Ensure no unintended changes to neighboring cells

## Constraints / Guardrails
- No neighbor interactions are allowed
- Applies to all glyphs (g1/g2/g3) uniformly
- Boundary cells are handled by ignoring non-existent neighbors

## Output
The updated board state with the clicked cell's value toggled
