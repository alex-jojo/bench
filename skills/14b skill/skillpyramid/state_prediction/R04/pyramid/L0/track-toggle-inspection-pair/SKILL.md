---
name: track-toggle-inspection-pair
description: |
  Toggle track between assigned inspection pair based on pre-press relationship
---

# Track Toggle Inspection Pair

## Purpose
Toggle the presence of the track between the assigned inspection pair stations (AB, CD, or BE) based on whether their connection is direct, indirect, or disconnected.

## When to Use
When a button press (K1, K2, or K3) is executed, and the inspection pair's relationship needs to be evaluated before modifying the track.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB for K1, CD for K2, BE for K3)
- Relationship classification of the pair (direct/indirect/disconnected)

## Workflow
1. Evaluate the pre-press relationship between the inspection pair stations
2. If the pair is direct (track exists), remove the track
3. If the pair is disconnected (no route exists), add the track
4. If the pair is indirectly connected (route exists via other stations), add the track

## Verification
Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press.

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., adding unrelated tracks like CE/DE)
- Assumes the inspection pair relationship classification is accurate
- Does not account for conflicting behaviors observed in some trajectories

## Output
Track between inspection pair is toggled based on pre-press relationship state

[reuse skill: track-toggle-inspection-pair | when: button press | provides: track toggle logic]
