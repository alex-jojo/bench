---
name: button-toggle-inspection-pair-track
description: |
  Toggle the track between a button's assigned inspection pair based on pre-press connectivity
---

# Button Toggle Inspection Pair Track

## Purpose
Toggle the direct track between the inspection pair (AB, CD, or BE) based on whether the pair is directly connected, indirectly connected, or disconnected before the button press.

## When to Use
When a button (K1, K2, or K3) is pressed, and the goal is to determine whether the inspection pair's track is added or removed based on its current connectivity state.

## Inputs / Expected Context
- The current track map state
- The inspection pair assigned to the pressed button (AB, CD, or BE)
- The connectivity status of the inspection pair (direct, indirect, or disconnected)

## Workflow
1. Check if the inspection pair has a direct track (exists in the map).
2. If direct: Remove the track between the pair.
3. If indirect or disconnected: Add the track between the pair.
4. Ensure no other tracks are modified except the inspection pair's track.

## Verification
- Confirm the track between the inspection pair is present if it was absent before the press (indirect/disconnected).
- Confirm the track between the inspection pair is absent if it was present before the press (direct).

## Constraints / Guardrails
- Only the inspection pair's track is affected; no other tracks are modified.
- Anomalies (e.g., K2 adding AC instead of CD) are noted as unresolved but do not invalidate this core rule.
- This skill assumes the button press strictly follows the inspection pair mapping.

## Output
- The track between the inspection pair is toggled (added or removed) based on its pre-press connectivity.
