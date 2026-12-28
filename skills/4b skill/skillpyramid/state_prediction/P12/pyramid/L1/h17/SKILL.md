---
name: state-prediction-p12-h17
description: |
  State-transition rules for glyphs g1, g2, and g3 with reusable cell-flip base operation.
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define state transitions for glyphs g1, g2, and g3, leveraging a reusable cell-flip base operation.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- For state updates based on glyph-specific neighbor rules.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Neighbor states (original values before click)

## Workflow
1. Identify the glyph of the clicked cell.
2. [reuse skill: cell-flip-base | when: clicked cell is g1 or g2 | provides: flipped clicked cell]
3. Apply glyph-specific neighbor rules:
   - For g1 or g3: Use neighbor_table for (clicked, neighbor) pairs.
   - For g2: No neighbor changes.
4. Update the board using original states.

## Verification
- Confirm clicked cell state toggles (0 ↔ 1).
- Validate neighbor updates match glyph-specific rules.
- Ensure no unintended state changes to non-clicked cells.

## Constraints / Guardrails
- Neighbors are clipped at board boundaries.
- Self-stencil (no neighbors) applies to g2.
- Neighbor_table_00_01_10_11 defines neighbor updates.
- Boundary conditions follow clip rules.

## Output
- Clicked cell flipped (0 ↔ 1).
- Neighbor states updated according to glyph-specific rules.
- Board state reflects simultaneous updates.
