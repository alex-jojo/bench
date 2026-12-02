---
name: state-prediction-p01-h16
description: |
  Skill for Transition Rules with Cell Toggle Reuse
---

# Skill for Transition Rules

## Purpose
Apply glyph-specific transition rules for cells, using a shared cell toggle operation as a foundational step.

## When to Use
When a cell is clicked and its value needs to be transitioned according to glyph-specific rules, with a shared cell toggle operation as the base.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current state (0 or 1)
- The original board state before any changes

## Workflow
1. [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value without neighbor effects]
2. **Glyph g1**: 
   - If the clicked cell was 0, toggle neighbors B and H.
   - If the clicked cell was 1, toggle neighbors A and G.
3. **Glyph g2**: 
   - If the clicked cell was 1, toggle neighbors D, F, B, and H.
   - If the clicked cell was 0, toggle neighbors E, G, and I.
4. **Glyph g3**: 
   - If the clicked cell was 0, toggle neighbors A, E, and G.
   - If the clicked cell was 1, toggle neighbors A, C, and E.

## Verification
Confirm the clicked cell's value has been toggled (0 ↔ 1) and neighbors have been adjusted according to glyph-specific rules.

## Constraints / Guardrails
- **Neighbor interactions**: Only apply glyph-specific neighbor toggles after the shared cell toggle.
- **State dependency**: Neighbor rules depend on the original cell state before the toggle.
- **Boundary behavior**: No edge case handling is included, as the trajectory does not cover boundary interactions.

## Output
The clicked cell's value is inverted (0 ↔ 1), and neighbors are adjusted according to glyph-specific rules.
