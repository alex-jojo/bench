---
name: state-prediction-p04-h11
description: |
  Skill for Transition Rules in P04 with flipped cell reuse
---

# Skill for Transition Rules in P04

## Purpose
Apply transition rules for P04 instance using a reusable cell-flip operation.

## When to Use
When handling cell clicks in the P04 instance with glyph-specific rules.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board
- The original board state for simultaneous updates

## Workflow
1. Identify the glyph of the clicked cell.
2. Check its current value (0 or 1).
3. Apply the rule:
   - For g1: [reuse flip-cell-value | when: clicked cell is g1 | provides: cell flip]
   - For g2: [reuse flip-cell-value | when: clicked cell is g2 | provides: cell flip]
   - For g3:
     - [reuse flip-cell-value | when: clicked cell is g3 | provides: cell flip]
     - Flip the left neighbor
4. Simultaneously update all affected cells using the original board state.

## Verification
Confirm the clicked cell's value is toggled while neighbors are updated according to glyph rules.

## Constraints / Guardrails
- Only affects the clicked cell and specified neighbors
- Applies to all glyph types (g1, g2, g3)
- Neighbor flips follow original rules for g3

## Output
The clicked cell's value is toggled with appropriate neighbor updates based on glyph type.
