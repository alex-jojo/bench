---
name: k3-green-split-rearrangement
description: |
  Atomic skill for K3 (Green) when cards are split
---

# K3 Green Split Rearrangement

## Purpose
Move the left green card to position 4 and the right green card to position 6 when both green cards are split across the queue halves.

## When to Use
Triggered when:
- Inspection color is Green (K3)
- Both green cards are in different halves (one in positions 1–3, one in 4–6)

## Inputs / Expected Context
- Queue with six distinct cards
- Both green cards located in different halves (positions 1–3 and 4–6)

## Workflow
[reuse skill: k3-green-split-rearrangement | when: split green cards | provides: rearrange green cards to positions 4 and 6]
1. Identify the left green card (in positions 1–3)
2. Identify the right green card (in positions 4–6)
3. Move the left green card to position 4
4. Move the right green card to position 6

## Verification
Confirm that:
- The original left green card is now in position 4
- The original right green card is now in position 6
- No other card positions are altered beyond these two swaps

## Constraints / Guardrails
- Only applicable when green cards are in SPLIT configuration
- Does not affect other card positions or colors
- Requires exactly two green cards in the queue

## Output
Queue state with green cards rearranged to positions 4 and 6 while maintaining all other card positions unchanged
