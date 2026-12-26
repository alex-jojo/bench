---
name: state-prediction-q12-h11
description: |
  Skill for Instance Q12 with card-position-rearrangement reuse
---

# State Prediction Q12 - Card Rearrangement Delegate

## Purpose
Execute card position rearrangements for K1 (B), K2 (G), and K3 (R) by delegating branch type determination and rearrangement logic to the shared card-position-rearrangement skill.

## When to Use
When pressing K1, K2, or K3 and the queue contains two cards of the inspection color (B, G, or R).

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, K3) with its assigned inspection color (B, G, R)
- Verification that the queue contains exactly two cards of the inspection color

## Workflow
1. Confirm the pressed key's inspection color (K1: B, K2: G, K3: R).
2. [reuse skill: card-position-rearrangement | when: key pressed and inspection color cards are present | provides: card rearrangement based on key and branch]

## Verification
- Confirm the queue contains exactly two cards of the inspection color before using the reuse reference.
- Validate the new queue state matches the expected rearrangement pattern for the specific key and branch type determined by the shared skill.

## Constraints / Guardrails
- Only applicable when the queue contains exactly two cards of the inspection color (handled by the shared skill).
- Does not handle cases with fewer or more than two inspection color cards (refer to shared skill for constraints).
- Requires explicit verification of exactly two inspection color cards before using the reuse reference.

## Output
A new queue state with cards rearranged according to the key's rule for the branch type determined by the shared card-position-rearrangement skill.
