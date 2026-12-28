---
name: state-prediction-p12-h03
description: |
  Skill Output with reuse of cell-flip-base for universal cell-flip operation
---

# State Prediction P12 H03

## Purpose
Applies universal cell-flip operation via cell-flip-base for glyph-specific neighbor rule execution.

## When to Use
- When a cell is clicked and needs its state toggled.
- As a foundational operation for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Glyph-specific neighbor rules (g1: right/down, g2: up/left, g3: left/down)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: any glyph clicked | provides: cell state flip]
3. Apply glyph-specific neighbor rules independently based on the clicked cell's glyph.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.
- Ensure neighbor effects follow glyph-specific rules.

## Constraints / Guardrails
- This base operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.
- Only the clicked cell's state is modified by the base operation.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
- Glyph-specific neighbor effects applied as per the clicked glyph's rules.
