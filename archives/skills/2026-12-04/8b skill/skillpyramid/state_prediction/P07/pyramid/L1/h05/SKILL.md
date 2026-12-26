---
name: state-prediction-p07-h05
description: |
  Applies glyph-specific state toggling using shared cell toggle operation
---

# Skill for Instance P07

## Purpose
Executes glyph-specific state transitions using a shared cell toggle operation.

## When to Use
- When applying glyph-specific state rules (g1/g2/g3) to individual cells
- As a specialized skill for instance P07's unique glyph rules

## Inputs / Expected Context
- Cell identifier (A-I)
- Current board state (0/1) for all cells
- Glyph type (g1/g2/g3) of the clicked cell

## Workflow
1. [reuse skill: toggle-cell-state | when: clicking any cell | provides: state toggle]
2. Apply glyph-specific rules to determine additional effects (if any)
3. Apply all changes simultaneously using the original board state

## Verification
- Confirm clicked cell's state has toggled (0 ↔ 1)
- Ensure no unintended neighboring cell modifications
- Validate glyph-specific rules are applied correctly

## Constraints / Guardrails
- Only affects the clicked cell's state
- Does not handle neighbor interactions
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Glyph-specific effects (if defined in separate rules)
