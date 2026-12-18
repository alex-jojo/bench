---
name: state-prediction-r07-h20
description: |
  Resolves map state changes by delegating track toggling to a reusable atomic skill.
---

# State Prediction - Button Action Resolution

## Purpose
Resolves the map state after a button press by applying the atomic track toggle operation defined by the inspection pair.

## When to Use
When analyzing the effect of a button press on the track map, specifically for buttons K1, K2, and K3.

## Inputs / Expected Context
- Inspection pair (e.g., "AB" for K1, "CD" for K2, "BE" for K3)
- Current map state (track presence/absence)

## Workflow
1. Identify the button's inspection pair (K1 → AB, K2 → CD, K3 → BE).
2. [reuse skill: toggle-inspection-pair-track | when: inspection pair is known | provides: deterministic track toggle]
3. Update the map state by toggling the track between the inspection pair stations.

## Verification
- Confirm the track between the inspection pair stations is toggled (added if absent, removed if present).
- Ensure no other tracks are modified outside the inspection pair.

## Constraints / Guardrails
- Only affects the track directly specified by the inspection pair.
- Relies on the atomic toggle operation being correctly defined in the referenced skill.

## Output
The updated map state with the inspection pair's track toggled.
