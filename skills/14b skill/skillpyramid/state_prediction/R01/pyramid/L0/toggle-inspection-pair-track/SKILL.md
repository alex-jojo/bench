---
name: toggle-inspection-pair-track
description: |
  Toggles the direct track between a button's assigned inspection pair (add if absent, remove if present)
---

# Toggle Inspection Pair Track

## Purpose
Provide a reusable atomic operation to toggle the direct track between two stations assigned to a button press.

## When to Use
When a button (K1, K2, or K3) is pressed, and the goal is to add/remove the direct track between its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- The current state of the track map
- The button pressed (K1, K2, or K3)
- The inspection pair assigned to the button (AB, CD, or BE)

## Workflow
[reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]
1. Check if the direct track between the inspection pair's stations exists in the current map.
2. If the track is present, remove it.
3. If the track is absent, add it.

## Verification
- Confirm that the track between the inspection pair's stations is toggled (added if absent, removed if present).
- Ensure no other tracks are modified as part of this operation.

## Constraints / Guardrails
- This operation applies only to the direct track between the inspection pair's stations.
- Does not affect indirect connections or other tracks.
- Assumes the inspection pair mapping is accurate (AB for K1, CD for K2, BE for K3).

## Output
The track map with the direct track between the inspection pair's stations toggled (added or removed).
