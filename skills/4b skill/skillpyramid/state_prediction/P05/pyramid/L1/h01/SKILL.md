---
name: state-prediction-p05-h01
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (Delegated Version)
---

# State-Transition Rules for Glyphs g1, g2, g3 (Delegated Version)

## Purpose
Implements glyph-based state transitions by delegating to a shared rule set for g1, g2, and g3. Applies core logic from the shared skill while maintaining task-specific context.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To determine the resulting state of the clicked cell and its neighbors.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: state-transition rules for glyphs g1, g2, g3]
2. Apply the shared skill's rules for the clicked glyph.
3. Update all cells simultaneously using the original board state.

## Verification
- Confirm that the clicked cell flips as expected (0↔1).
- Verify that neighbor changes (e.g., down or right neighbors) follow the glyph-specific rules.
- Ensure no unintended side effects or boundary violations (e.g., out-of-bounds neighbors).

## Constraints / Guardrails
- Only apply neighbor changes if the neighbor exists (clip at board boundaries).
- Rules are based on observed patterns in the trajectory; untested cases may require further refinement.
- Do not chain clicks or modify cells beyond the defined rules.

## Output
The updated state of the clicked cell and its neighbors after applying the glyph-specific rules.
