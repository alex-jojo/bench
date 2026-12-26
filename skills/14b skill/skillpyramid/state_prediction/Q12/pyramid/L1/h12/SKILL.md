---
name: state-prediction-q12-h12
description: |
  Skill: Key Press Rearrangement Rules for Q12 (Delegates to Card Position Rearrangement)
---

# Key Press Rearrangement Rules for Q12

## Purpose
Execute card position rearrangements for key presses (K1, K2, K3) by delegating to the shared card-position-rearrangement logic.

## When to Use
When a key (K1, K2, K3) is pressed and the queue contains exactly two cards of the inspected color (B, G, R). The branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) must be determinable from their positions.

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, K3) with its assigned inspection color (K1: B, K2: G, K3: R)

## Workflow
1. [reuse skill: card-position-rearrangement | when: key pressed with valid branch type | provides: card position rearrangement based on key and branch]
2. Apply the result of the reuse to update the queue state.

## Verification
- Confirm the branch type was correctly determined by the reused skill.
- Validate the queue state matches the expected rearrangement pattern from the source observations.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Unresolved cases from original observations (e.g., K1-BOTH_LEFT, K2-BOTH_RIGHT, K3-BOTH_RIGHT) remain unsupported.
- Does not handle invalid states where branch type cannot be determined.

## Output
A new queue state with cards rearranged according to the key's rule for the determined branch type, as defined in the card-position-rearrangement skill.
