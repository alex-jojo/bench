---
name: state-prediction-p10-h14
description: |
  Skill for Instance P10 using toggle-clicked-cell
---

# Skill for Instance P10

## Purpose
Applies glyph-specific transition rules to the P10 board by reusing the atomic `toggle-clicked-cell` operation for value inversion. Maintains boundary handling and neighbor-agnostic behavior.

## When to Use
- When applying transition rules to the P10 board
- For glyph-specific cell interactions (g1, g2, g3) with value toggling

## Inputs / Expected Context
- The board state (ABCDEFGHI) with cell values 0/1
- The clicked cell's glyph (g1, g2, g3)
- The clicked cell's position (row, column)

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Trigger Toggle**: [reuse skill: toggle-clicked-cell | when: clicking glyph cell | provides: toggle] to invert the clicked cell's value.
3. **Boundary Check**: Clip at board boundaries if necessary (no neighbor changes).
4. **Verify**: Confirm the clicked cell's value has been inverted (0 ↔ 1).

## Verification
- Confirm the clicked cell's value has been toggled
- Ensure no unintended neighbor modifications
- Validate boundary behavior matches "ignore non-existent neighbors" constraint

## Constraints / Guardrails
- Only affects the clicked cell
- No neighbor modifications (clips at boundaries)
- Does not trigger chained updates or neighbor-dependent rules
- Glyph-specific rules retain task-specific logic while reusing atomic toggle operation

## Output
The updated board state with the clicked cell's value inverted (0 ↔ 1)
