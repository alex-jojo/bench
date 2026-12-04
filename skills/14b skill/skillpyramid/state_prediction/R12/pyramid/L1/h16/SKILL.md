---
name: state-prediction-r12-h16
description: |
  Provisional Skill for Button Actions with CD Toggle Delegation
---

# Provisional Skill for Button Actions

## Purpose
Execute button-press actions for K1, K2, and K3 buttons while handling CD track toggling via a shared atomic skill.

## When to Use
When processing button presses for stations AB (K1), CD (K2), or BE (K3) in a track prediction task.

## Inputs / Expected Context
- Current track map state
- Relationship classification for inspection pairs (direct/indirect/disconnected)
- Button press action (K1, K2, or K3)

## Workflow
1. For **K1 (AB)**:
   - Toggle the track between A and B.
   - Confirmed in steps 2 (added AB) and 5 (removed AB).
   - Note: Step 1 anomaly (added AE instead of AB) requires investigation.

2. For **K2 (CD)**:
   [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: toggle CD track based on relationship state]

3. For **K3 (BE)**:
   - Toggle the track between B and E.
   - Confirmed in step 3 (added BE).
   - Note: Step 4 conflict (added AD instead of BE) requires investigation.

## Verification
- Confirm K1 toggles AB track (added/removed) based on observations.
- Verify K2 toggles CD track via the shared atomic skill.
- Confirm K3 toggles BE track (with noted anomalies).

## Constraints / Guardrails
- K1 and K3 actions may have unverified edge cases (steps 1 and 4).
- K2 action is fully delegated to the shared atomic skill.
- Always follow the "same button and relationship always select the same edit" principle.

## Output
- Updated track map reflecting button-press actions.
- Terminal reward of 1 if goal reached within action budget.
