---
name: state-prediction-q12-h07
description: |
  Skill for Instance Q12 with card position rearrangement delegation
---

# State Prediction for Instance Q12

## Purpose
Execute key-press actions for instance Q12 by delegating card position rearrangement to a shared atomic operation.

## When to Use
When executing steps H07-1 through H07-7 for instance Q12, specifically when pressing keys K1, K2, or K3.

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, or K3)

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press | provides: card permutation based on key-specific rules and branch type determination]
2. Apply the resulting permutation to generate the next queue state.

## Verification
- Confirm the permutation matches the expected pattern for the key and branch type as documented in original observations (H07-1, H07-2, etc.).
- Ensure the shared skill correctly determines the branch type and applies the corresponding rearrangement rule.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color (determined by the key) exist in the queue.
- Unresolved branches (K1 SPLIT/BOTH_RIGHT, K3 BOTH_LEFT) require additional observations.
- Does not handle invalid states with fewer/more than two cards of the inspected color.

## Output
A new queue state with cards rearranged according to key-specific rules for the branch type determined by the shared skill.
