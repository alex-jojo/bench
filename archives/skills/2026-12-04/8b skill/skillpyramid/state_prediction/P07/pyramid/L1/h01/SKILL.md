---
name: state-prediction-p07-h01
description: |
  Skill for State-Transition Rules of Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for State-Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific state transition rules using a reusable toggle operation for cell state inversion.

## When to Use
- When applying state transition rules for g1, g2, or g3 glyphs
- As a specialized skill for tasks requiring glyph-specific logic with shared toggle operations

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) for task-specific rules

## Workflow
1. Identify the clicked cell (A-I) and its glyph type
2. Check the current state (0 or 1) of the cell
3. Apply glyph-specific rules:
   - For **g1**: [reuse skill: toggle-cell-state | when: clicked and original state is 1 | provides: toggle cell state]
   - For **g3**:
     - If original state is 1: [reuse skill: toggle-cell-state | when: clicked and original state is 1 | provides: toggle cell state] and toggle left neighbor
     - If original state is 0: [reuse skill: toggle-cell-state | when: clicked and original state is 0 | provides: toggle cell state]
   - For **g2**: Apply uncertain rules (no data available for transitions)
4. Apply all changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1) for applicable rules
- Ensure no neighboring cells were modified unless explicitly stated
- Validate that uncertain rules for g2 are handled appropriately

## Constraints / Guardrails
- Only affects the clicked cell unless explicitly stated for neighbors
- Does not handle neighbor interactions for g3 when state is 1
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state
- Maintains uncertainty for g2 rules due to lack of data

## Output
- Updated cell state (0 ↔ 1) for applicable rules
- Uncertain output for g2 rules due to insufficient data
