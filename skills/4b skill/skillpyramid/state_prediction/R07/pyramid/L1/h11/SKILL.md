---
name: state-prediction-r07-h11
description: |
  Predicts track map changes based on button presses, delegating track toggling to a dedicated skill.
---

# State Prediction - H11

## Purpose
Predicts track map modifications caused by button presses, leveraging a reusable track toggling mechanism for inspection pair stations.

## When to Use
- When analyzing button press effects on track maps involving inspection pairs (AB, CD, BE).
- When resolving inconsistencies in track addition/removal patterns.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks between stations).
- Inspection pair associated with the button press (AB, CD, BE).
- Trajectory of previous button presses and track modifications.

## Workflow
1. Identify the inspection pair linked to the button press (K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: button press | provides: track state toggle]
3. Verify that the track between the inspection pair's stations is toggled based on its current presence.
4. Document anomalies (e.g., unexpected track additions like CE when pressing K1) as potential edge cases.

## Verification
- Confirm that the inspection pair's track is toggled as expected.
- Validate that anomalies (e.g., CE addition with K1) are flagged as inconsistent with the primary toggle mechanism.
- Ensure that the skill correctly handles state-dependent behavior, including track additions outside the inspection pair.

## Constraints / Guardrails
- The track toggle operation is context-sensitive and depends on the current track map state.
- Anomalies (e.g., CE addition with K1) may occur but should be treated as exceptions rather than standard behavior.
- The skill assumes consistency in the button's effect unless contradicted by evidence.

## Output
- A track map updated with the toggled inspection pair track.
- Documentation of anomalies and their potential causes.
