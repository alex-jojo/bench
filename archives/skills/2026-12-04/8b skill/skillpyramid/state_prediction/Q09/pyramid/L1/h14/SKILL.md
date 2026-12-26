---
name: state-prediction-q09-h14
description: |
  Skill: Card Rearrangement Rules for K1, K2, K3 Based on Color Positioning
---

# Skill: Card Rearrangement Rules for K1, K2, K3 Based on Color Positioning

## Applicability
- These rules are derived from trajectory H14, where the key presses altered the queue as observed. For example:
  - **K1** in step 2 (both right) moved Red cards left.
  - **K2** in step 3 (split) moved the left Blue card right.
  - **K3** in step 1 (split) moved the right Green card left.

## Evidence
- **Trajectory H14** confirms the rules for K1, K2, and K3 in split and both-right scenarios. The terminal reward (1) validates these steps led to the goal.
- **Untested Possibilities**: Rules for both-left cases or other split configurations may vary. For example, K3's behavior when both cards are left remains unconfirmed.

## Workflow
1. [reuse skill: card-position-state-and-movement | when: determine position state and apply movement | provides: updated queue state]
2. Confirm the queue state after movement matches the expected rearrangement based on the key and state.

## Constraints / Guardrails
- Assumes the same key and case use consistent rules.
- No effect if cards are already in target positions (e.g., K3 in step 4).
