---
name: state-prediction-p09-h12
description: |
  When to use state-prediction-p09-h12.
---

# Skill: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Defines transition rules for glyphs g1, g2, and g3, leveraging a foundational cell-flip operation for consistency.

## When to Use
- When applying transition rules for glyphs g1, g2, or g3 in a 3x3 grid.
- As a lower-level skill for higher-level state prediction tasks.

## Inputs / Expected Context
- A cell with a defined glyph (g1, g2, or g3).
- The cell's current value (0 or 1).
- The clicked cell's position and glyph.

## Workflow
1. [reuse skill: cell-flip-base | when: clicking g1 or g3 | provides: cell flip with no neighbors]  
   - For g1 or g3, toggle the clicked cell's value (0→1 or 1→0) with no neighbor modifications.
2. [reuse skill: cell-flip-base | when: clicking g2 | provides: cell flip with no neighbors]  
   - For g2, toggle the clicked cell's value (0→1 or 1→0) and apply additional up-neighbor toggling.
3. For g2, after applying the base flip, check if the cell has an up neighbor and toggle it if applicable.

## Verification
- Confirm the clicked cell's value has toggled (0→1 or 1→0).
- Ensure no neighboring cells are modified unless specified by glyph rules (e.g., g2's up-neighbor toggling).

## Constraints / Guardrails
- No neighbor modifications are applied unless explicitly required by glyph rules.
- Assumes the clicked cell is within bounds and has valid neighbors.
- Applies to all glyphs (g1, g2, g3) regardless of their specific rules.

## Output
The clicked cell's value is flipped (0→1 or 1→0), with additional neighbor modifications as per glyph-specific rules.
