---
name: state-prediction-r07-h09
description: |
  Predicts the state of inspection pair stations (AB, CD, BE) before a button press, using a reusable track toggle mechanism.
---

# State Prediction for Inspection Pairs

## Purpose
Predicts the connectivity state (direct, indirect, disconnected) of inspection pair stations (AB, CD, BE) before a button press, leveraging a reusable track toggle mechanism.

## When to Use
- When analyzing the pre-press state of inspection pair stations (AB, CD, BE).
- When verifying button press effects on track maps.

## Inputs / Expected Context
- Current track map state (which tracks are present).
- Inspection pair associated with the button press (AB, CD, BE).

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: inspection pair state check | provides: track toggle logic]
3. Check the current state of the track between the inspection pair's stations:
   - If the track exists, remove it.
   - If the track does not exist, add it.
4. Determine connectivity based on the updated track map:
   - **Direct**: Track exists between stations.
   - **Indirect**: Stations are connected via other stations.
   - **Disconnected**: No route connects the stations.
5. Record the pre-press state for the inspection pair.

## Verification
- Confirm that the track toggle logic correctly modifies the inspection pair's track based on its presence in the track map.
- Ensure that the button press's effect aligns with the inspection pair's mapping, even when contextual dependencies (e.g., track additions) arise.

## Constraints / Guardrails
- The track toggle logic strictly operates on the inspection pair's stations (AB, CD, BE).
- Anomalies like unintended track additions (e.g., DE) are considered contextual dependencies handled by the toggle mechanism.
- The skill assumes consistency in button effects unless contradicted by evidence.

## Output
- The pre-press connectivity state (direct, indirect, disconnected) of the inspection pair stations.
