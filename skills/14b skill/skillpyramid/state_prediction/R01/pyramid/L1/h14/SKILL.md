---
name: state-prediction-r01-h14
description: |
  Provisional Skill for Instance H14 with Toggle Reuse
---

# Toggle Inspection Pair Track (Reused Operation)
[reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle between inspection pair]

## Purpose
Delegate to the atomic `toggle-inspection-pair-track` operation to toggle direct tracks between inspection pairs (AB, CD, or BE) assigned to buttons K1, K2, or K3.

## When to Use
When a button (K1, K2, or K3) is pressed, and the goal is to add/remove the direct track between its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- The current state of the track map
- The button pressed (K1, K2, or K3)
- The inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. Delegate to `toggle-inspection-pair-track` to toggle the direct track between the inspection pair's stations.

## Verification
- Confirm that the direct track between the inspection pair's stations is toggled (added if absent, removed if present).
- Ensure no other tracks are modified as part of this operation.

## Constraints / Guardrails
- This operation applies only to the direct track between the inspection pair's stations.
- Does not affect indirect connections or other tracks.
- Assumes the inspection pair mapping is accurate (AB for K1, CD for K2, BE for K3).

## Output
The track map with the direct track between the inspection pair's stations toggled (added or removed).
