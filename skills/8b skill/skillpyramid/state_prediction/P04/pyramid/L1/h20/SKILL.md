---
name: state-prediction-p04-h20
description: |
  Apply glyph-specific transition rules using a shared flip operation for board state updates
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules to a board state using a shared flip operation for clicked cells.

## When to Use
When resolving board transitions for glyphs g1, g2, or g3 with their respective neighbor interaction rules.

## Inputs / Expected Context
- Current board state (cells A-I)
- Clicked cell identifier (A-I)
- Glyph type of clicked cell (g1/g2/g3)

## Workflow
1. [reuse skill: flip-cell-value | when: cell is clicked | provides: basic value toggle]
2. Apply glyph-specific neighbor rules based on clicked cell's value:
   - For g1: No neighbor changes
   - For g2: No neighbor changes
   - For g3: 
     - If clicked cell is 1: Flip left neighbor
     - If clicked cell is 0: Flip right neighbor

## Verification
Confirm:
- Clicked cell value is toggled (0→1 or 1→0)
- Neighbor changes match glyph-specific rules
- All updates are applied simultaneously using original board state

## Constraints / Guardrails
- Neighbor interactions are strictly defined by glyph type
- No chained clicks or delayed effects
- Must use original board state for all calculations

## Output
Updated board state with:
- Clicked cell value flipped
- Appropriate neighbor changes per glyph rules
