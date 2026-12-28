---
name: state-prediction-p10-h16
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Defines state transitions for glyphs g1, g2, and g3 based on cell clicks and neighbor effects.

## When to Use
- When applying state transitions for glyphs g1, g2, or g3.
- When a cell is clicked and its glyph determines the flip behavior.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The cell's original value (0 or 1).
- The original state of neighboring cells (for stencil-defined effects).

## Workflow
1. [reuse skill: cell-flip-operation | when: glyph is g1, g2, or g3 | provides: cell flip and neighbor effects]
2. Apply the operation using the original board state before the click.
3. For g1 (B, D, H): 
   - If clicked on 1, the cell becomes 0; no neighbors change.
   - If clicked on 0, the cell becomes 1; no neighbors change (inferred).
4. For g3 (A, C, G, I): 
   - If clicked on 0, the cell becomes 1, and left/down neighbors are flipped if their original value is 0.
   - If clicked on 1, the cell becomes 0; no neighbors change.
5. For g2 (E, F, G): 
   - [reuse skill: cell-flip-operation | when: glyph is g2 | provides: cell flip and neighbor effects]
   - No rules can be determined from the provided trajectory; assumed patterns are hypothetical.

## Verification
- Confirm the cell's value has flipped (0↔1) as per the glyph's rules.
- Verify neighbor changes match the glyph's defined rules.
- Ensure the reuse reference is correctly applied for all glyphs.

## Constraints / Guardrails
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).
- Clip at board boundaries; ignore out-of-bounds neighbors.
- Use the original board state for all calculations.
- For g2, assumed patterns are not confirmed and should be treated as hypothetical.

## Output
- The clicked cell's value flipped (0↔1).
- Neighbor values updated according to the glyph's rules.
