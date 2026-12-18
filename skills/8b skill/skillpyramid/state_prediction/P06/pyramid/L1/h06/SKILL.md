---
name: state-prediction-p06-h06
description: |
  Skill for P06: Board Transition Rules with Reused Flipping Logic
---

# Skill for P06: Board Transition Rules

## Purpose
Apply board transition rules for P06 by reusing a shared cell-flipping operation with glyph and value-based neighbor interactions.

## When to Use
- When applying transition rules for P06's board state.
- When a cell's glyph (g1, g2, g3) and value (0/1) are known.
- When neighbor interactions depend on glyph and value.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, g3).
- The cell's value (0 or 1) before the click.
- The original board state for simultaneous updates.
- Neighbor positions relative to the clicked cell.

## Workflow
1. **Identify Glyph**: Determine the glyph (g1, g2, g3) of the clicked cell.
2. **Check Value**: Note the cell's value (0 or 1) before the click.
3. **Apply Flipping Logic**: 
   - [reuse skill: cell-flipping-with-glyph-value-neighbor-interaction | when: glyph | provides: flip cell and neighbors based on glyph and value]
4. **Boundary Handling**: Ignore out-of-bounds neighbors.
5. **Simultaneous Updates**: Apply changes using the original board state.

## Verification
- Confirm the clicked cell's value is toggled (0 ↔ 1).
- Validate neighbor interactions match glyph-specific rules.
- Ensure boundary conditions are handled.

## Constraints / Guardrails
- Assumes neighbor interactions are defined by glyph-specific rules in the shared skill.
- Requires the original board state for updates.
- Does not handle unresolved cases (e.g., g3 when clicked as 0).

## Output
- Updated board state with applied rules.
