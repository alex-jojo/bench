---
name: state-prediction-p12-h13
description: |
  When to use state-prediction-p12-h13.
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Universal capability to apply glyph-specific state transitions when cells are clicked, leveraging a core cell-flip operation for base state toggling.

## When to Use
- When a cell is clicked and needs its state toggled based on its glyph.
- As a foundational operation for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Glyph-specific neighbor rules (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down)

## Workflow
1. Identify the clicked cell's glyph and state.
2. [reuse skill: cell-flip-base | when: clicking a cell and toggling its state | provides: flipped cell value (0 ↔ 1)]
3. Apply glyph-specific neighbor rules independently based on the clicked cell's glyph.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.
- Ensure neighbor effects align with glyph-specific rules.

## Constraints / Guardrails
- This base operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.
- No chained clicks or partial updates.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
- Final board state reflecting all applied transitions.
