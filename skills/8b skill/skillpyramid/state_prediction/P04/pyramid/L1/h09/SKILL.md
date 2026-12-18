---
name: state-prediction-p04-h09
description: |
  Skill for P04: Transition Rules for Glyphs g1, g2, g3 with flipped cell reuse
---

# Skill for P04: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a reusable flip-cell operation for clicked cells.

## When to Use
When handling transition rules for glyphs g1, g2, and g3 in P04, with cell flipping as a shared operation.

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 board

## Workflow
1. **Identify the glyph** of the clicked cell (A–I).  
2. **Check its current value** (0 or 1).  
3. **Apply the rule**:  
   - For **g1**: [reuse skill: flip-cell-value | when: cell is clicked as 0 | provides: flip cell]. No neighbor changes.  
   - For **g2**: [reuse skill: flip-cell-value | when: cell is clicked as 1 | provides: flip cell]. No neighbor changes.  
   - For **g3**: [reuse skill: flip-cell-value | when: cell is clicked as 0 | provides: flip cell]. Flip **left neighbor** (if exists) using original board state.  
4. **Simultaneously update** all affected cells using the original board state.  

## Verification
Confirm the clicked cell's value is toggled and neighbors are modified according to glyph-specific rules.

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors as defined by glyph rules
- Uses flip-cell-value for core cell flipping
- Preserves boundary handling for leftmost columns (no left neighbor for g3)

## Output
The clicked cell's value is toggled, and neighbors are modified according to glyph-specific rules.
