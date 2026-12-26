---
name: self-toggle
description: |
  Toggle clicked cell value without affecting neighbors for instance P07
---

# Self-Toggle for Instance P07

## Purpose
Toggle the value of a clicked cell (0 ↔ 1) for any glyph (g1, g2, g3) without affecting neighboring cells

## When to Use
When any cell in instance P07 is clicked, regardless of its glyph or current value (0 or 1)

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell (A-I)

## Workflow
1. Identify the clicked cell's current value
2. Flip the value (0 → 1 or 1 → 0)
3. Leave all neighboring cells unchanged

## Verification
Confirm that only the clicked cell's value has changed in the board state

## Constraints / Guardrails
- Only applicable to instance P07
- Does not account for neighbor interactions (no evidence observed)
- Does not handle repeated clicks or state-dependent neighbor rules

## Output
Board state with the clicked cell's value toggled, all other cells unchanged
