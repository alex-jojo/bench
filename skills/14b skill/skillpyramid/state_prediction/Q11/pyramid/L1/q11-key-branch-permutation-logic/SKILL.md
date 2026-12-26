---
name: q11-key-branch-permutation-logic
description: |
  High-level pattern for key-branch permutation in Q11 instance
---

# Key-Branch Permutation Logic for Q11

## Purpose
Define a reusable schema for rearranging the queue based on the inspected color's branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) and the pressed key (K1, K2, K3).

## When to Use
When executing actions in the Q11 instance, after identifying the branch of the inspected color's cards for the pressed key.

## Inputs / Expected Context
- Current queue state (six distinct cards)
- Inspection colors map (`{"K1": "R", "K2": "G", "K3": "B"}`)
- Pressed key (K1, K2, or K3)

## Workflow
1. Identify the two cards of the inspected color for the pressed key.
2. Determine their branch:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **BOTH_RIGHT**: Both cards in positions 4–6
   - **SPLIT**: One card in positions 1–3, one in 4–6
3. Apply the key-specific permutation rule for the identified branch (detailed in lower-level skills).

## Verification
- Confirm the branch classification matches the current queue state.
- Ensure the permutation rule for the key-branch pair is applied as defined in the corresponding lower-level skill.

## Constraints / Guardrails
- Permutation rules are key- and branch-specific; refer to lower-level skills for exact logic.
- This skill does not implement permutations directly but provides the structural framework for their application.

## Output
A queue state transformed according to the key-branch permutation rule, preserving the six distinct cards in a new order.
