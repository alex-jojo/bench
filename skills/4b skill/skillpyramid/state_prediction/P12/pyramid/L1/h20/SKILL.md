---
name: state-prediction-p12-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with delegated cell-flip base operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define state transitions for glyphs g1, g2, and g3, delegating core cell-flip operations to a reusable base skill.

## When to Use
- When applying glyph-specific state transitions for a 3x3 grid.
- When a cell is clicked and needs its state toggled, with neighbor effects based on glyph rules.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Original board state (before click)

## Workflow
1. Identify the clicked cell's glyph and original state.
2. [reuse skill: cell-flip-base | when: cell clicked | provides: flipped cell state]
3. Apply glyph-specific neighbor rules using the original board state:
   - For **g1**: If cell is 1, flip down neighbor.
   - For **g2**: 
     - If cell is 0, flip up neighbor.
     - If cell is 1, flip right neighbor.
   - For **g3**: If cell is 0, flip left and down neighbors.
4. Apply all changes simultaneously using the original board state.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify neighbor states match glyph-specific rules applied to the original state.

## Constraints / Guardrails
- Boundary conditions (e.g., no up neighbor, no right neighbor) are ignored.
- Neighbor effects are applied independently of the clicked cell's value.
- The base skill handles only the cell flip; neighbor rules are glyph-specific.

## Output
- Updated board state after applying glyph-specific transitions.
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states modified according to glyph rules.
