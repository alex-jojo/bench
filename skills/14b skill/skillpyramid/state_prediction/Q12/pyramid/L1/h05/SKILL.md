---
name: state-prediction-q12-h05
description: |
  Skill for Instance Q12 with card-position-rearrangement delegation
---

# State Prediction for Instance Q12

## Purpose
Predict queue state transitions based on key presses and observed behavior from trajectory H05, delegating card rearrangement to a shared atomic operation.

## When to Use
When simulating key presses (K1, K2, K3) in Instance Q12 and observing state transitions under the constraints of trajectory H05.

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, K3) with associated inspection color (K1: B, K2: G, K3: R)
- Observed behavior from trajectory H05 (specific to K3/BOTH_LEFT and K1/SPLIT cases)

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on their positions.
3. [reuse skill: card-position-rearrangement | when: key press with valid branch type | provides: card position rearrangement]

## Verification
- Confirm branch type matches positions of inspected color cards.
- Validate that the rearrangement result from the shared skill aligns with trajectory H05's confirmed cases:
  - K3 (Red) with BOTH_LEFT: [3,1,2,4,5,6]
  - K1 (Blue) with SPLIT: [5,1,2,3,4,6]
- Ensure no changes are made outside the confirmed cases (K3/BOTH_LEFT and K1/SPLIT).

## Constraints / Guardrails
- Only applies to confirmed cases from trajectory H05 (K3/BOTH_LEFT and K1/SPLIT).
- Does not handle untested cases (K1/BOTH_LEFT, K1/BOTH_RIGHT, K3/SPLIT, K3/BOTH_RIGHT) or other keys (K2/Green).
- Rearrangement outcomes are validated against H05-specific rules despite using a shared operation.

## Output
A new queue state with cards rearranged according to the key's rule for the determined branch type, limited to the confirmed cases in trajectory H05.
