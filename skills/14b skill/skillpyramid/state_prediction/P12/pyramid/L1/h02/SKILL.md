---
name: state-prediction-p12-h02
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (with reused cell flip operation)
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define glyph-specific neighbor update rules while reusing the universal cell-value-flip operation for the clicked cell.

## When to Use
When executing state transitions for any glyph (g1/g2/g3) in a 3x3 grid, after applying the universal cell-value-flip operation.

## Inputs / Expected Context
- Current board state (cell values 0/1 and glyph types)
- Clicked cell identifier (A-I)
- Original board state before any clicks (for simultaneous updates)

## Workflow
1. [reuse skill: cell-value-flip | when: any cell click | provides: toggle clicked cell value]
2. For the clicked cell:
   - If glyph is g1: 
     - If pre-click value was 1: flip right and down neighbors
     - If pre-click value was 0: flip left neighbor
   - If glyph is g2: 
     - If pre-click value was 1: flip up neighbor
     - If pre-click value was 0: no neighbor changes
   - If glyph is g3: No observations available (unresolved)
3. Apply all changes simultaneously using original board state
4. Clip updates at board boundaries

## Verification
Confirm:
- Clicked cell value was toggled via cell-value-flip
- Neighbor updates match glyph-specific rules
- No unintended changes to non-target cells

## Constraints / Guardrails
- Neighbor updates depend on pre-click value (0/1)
- Only apply to immediate neighbors (no chained reactions)
- Use original board state for simultaneous updates
- g3 rules remain unresolved due to lack of observations

## Output
Updated board state with toggled clicked cell and glyph-specific neighbor changes
