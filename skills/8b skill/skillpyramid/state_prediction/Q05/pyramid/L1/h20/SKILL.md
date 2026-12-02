---
name: state-prediction-q05-h20
description: |
  Skill that applies color-position-based rearrangement specifically to split cases, with noted edge cases.
---

# Color-Position-Based Rearrangement (Split Case)

## Purpose
Trigger position-based color rearrangement for split card states using standardized rules.

## When to Use
- When a key press is associated with a color (K1/B, K2/R, K3/G)
- **Specifically for split** positional states (one card in each half)

## Inputs / Expected Context
- A queue of six distinct cards with IDs
- A key press associated with a color (K1, K2, or K3)
- The positional state of the two cards of the color must be **SPLIT**

## Workflow
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).
2. **Confirm the positional state** is **SPLIT** (one card in 1–3, one in 4–6).
3. [reuse skill: color-position-rearrangement | when: split | provides: swap split cards between halves]
4. **Cost one action** regardless of queue change.

## Verification
- Confirm the positional state of the color cards before and after the action.
- Ensure the split cards are swapped between halves.
- Verify the action cost is applied.

## Constraints / Guardrails
- Only applies to **split** positional states; other states use different rules.
- The action costs one action even if the queue remains unchanged.
- This skill assumes consistent behavior across all instances for the same color and split state.

## Output
A rearranged queue with split cards swapped between halves, following the shared mechanism.
