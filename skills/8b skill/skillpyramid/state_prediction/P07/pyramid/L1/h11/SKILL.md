---
name: state-prediction-p07-h11
description: |
  Skill for Transition Rules in Glyph-Based Board Manipulation with Reused Toggle Operation
---

# Skill for Transition Rules in Glyph-Based Board Manipulation

## Purpose
Defines transition rules for glyphs (g1, g2, g3) using a reusable toggle operation for cell state inversion.

## When to Use
- Applying glyph-specific rules that require toggling cell states
- When distinguishing between 0/1 states affects neighbor interactions

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, g3) for state transition logic

## Workflow
1. Identify the clicked cell (A-I) and its glyph (g1, g2, g3)
2. Check the cell's pre-click value (0 or 1)
3. [reuse skill: toggle-cell-state | when: cell click | provides: state inversion]
4. Apply the change simultaneously with other cells using the original board state
5. Clip at boundaries (no changes for edge cells if rules involve neighbors)

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure no neighboring cells were modified
- Validate glyph-specific behavior matches expected patterns

## Constraints / Guardrails
- Only affects the clicked cell
- Does not handle neighbor interactions
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state
- Glyph-specific behavior must be implemented in higher-level rules

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Maintains original glyph distinctions for task-specific logic
