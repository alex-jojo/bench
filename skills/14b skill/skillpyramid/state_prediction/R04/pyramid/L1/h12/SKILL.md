---
name: state-prediction-r04-h12
description: |
  Provisional Skill for Trajectory H12 using track toggle inspection pair
---

# Provisional Skill for Trajectory H12

## Purpose
Delegate track toggling for inspection pairs (AB, CD, BE) to the shared `track-toggle-inspection-pair` skill, which evaluates pre-press relationships and modifies tracks accordingly.

## When to Use
When a button press (K1, K2, or K3) is executed, and the inspection pair's relationship needs to be evaluated before modifying the track.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB for K1, CD for K2, BE for K3)
- Relationship classification of the pair (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track between inspection pair based on pre-press relationship]
2. Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press.

## Verification
Confirm the track between the inspection pair is toggled (present if absent, absent if present) after the button press.

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., adding unrelated tracks like CE/DE)
- Assumes the inspection pair relationship classification is accurate
- Does not account for conflicting behaviors observed in some trajectories (e.g., steps 1, 4, 6, 7, 8)
- Relies on the accuracy of the `track-toggle-inspection-pair` skill's implementation

## Output
Track between inspection pair is toggled based on pre-press relationship state
