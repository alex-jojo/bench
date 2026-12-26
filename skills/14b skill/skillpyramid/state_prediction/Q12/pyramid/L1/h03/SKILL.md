---
name: state-prediction-q12-h03
description: |
  Skill: Key-Color Rearrangement Rules for Q12 (with reuse)
---

# Key-Color Rearrangement Rules for Q12

## Purpose
Execute confirmed key-color rearrangement rules for Q12 by delegating to the shared card-position-rearrangement skill, while noting unresolved cases.

## When to Use
When pressing K1, K2, or K3 and the queue contains two cards of the inspected color (B, G, R) in a confirmed branch configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, or K3)
- Confirmed branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the inspected color

## Workflow
1. [reuse skill: card-position-rearrangement | when: key pressed and branch confirmed | provides: card position rearrangement]
2. If branch is **BOTH_LEFT** for K1 (B), delegate to card-position-rearrangement with rule: Swap positions 2 ↔ 4  
3. If branch is **BOTH_RIGHT** for K3 (R), delegate to card-position-rearrangement with rule: Swap positions 1 ↔ 6  
4. If branch is **SPLIT** for K2 (G), delegate to card-position-rearrangement with rule: Swap positions 3 ↔ 6  
5. If branch is **BOTH_LEFT** for K2 (G), this case remains unconfirmed and requires further testing.

## Verification
- Confirm the branch type matches the positions of the inspected color cards.
- Ensure the specific rule for the key and branch is correctly applied through the reuse reference.
- Note that unconfirmed K2 (G) BOTH_LEFT cases are not handled by this skill.

## Constraints / Guardrails
- Only applies to confirmed branch types and keys with established rules.
- Does not handle unconfirmed or ambiguous cases (e.g., K2 (G) BOTH_LEFT).
- Requires accurate branch type determination before delegation.

## Output
A new queue state with cards rearranged according to the confirmed key-branch rule, or an unmodified queue if the case is unconfirmed.
