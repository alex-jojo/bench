---
name: state-prediction-r07-h12
description: |
  Predicts the classification of inspection pair stations (AB, CD, BE) before a button press based on track connectivity and toggling logic.
---

# State Prediction for Inspection Pairs

## Purpose
Predicts whether an inspection pair (AB, CD, BE) is direct, indirect, or disconnected before a button press, using track connectivity and toggle logic.

## When to Use
- When evaluating the state of inspection pairs (AB, CD, BE) before a button press.
- When determining the effect of a button press on track connectivity.

## Inputs / Expected Context
- Current track map state (which tracks are present).
- Inspection pair associated with the button press (AB, CD, BE).

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. Check the current state of the track between the two stations in the inspection pair:
   - If the track exists, remove it.
   - If the track does not exist, add it.
   [reuse skill: track-toggle-between-pairs | when: inspection pair track needs toggling | provides: toggles track based on current state]
3. Determine the classification of the pair based on the updated track map:
   - **Direct**: Track exists between the stations.
   - **Indirect**: Stations are connected via other stations.
   - **Disconnected**: No route connects the stations.

## Verification
- Confirm that the track between the inspection pair's stations is toggled as described.
- Validate that the classification matches the updated track map state.

## Constraints / Guardrails
- The toggle logic depends on the current track map state.
- Inspection pairs (AB, CD, BE) are primary targets, though anomalies (e.g., modifying unrelated tracks) may occur.
- The skill assumes consistency in button effects unless contradicted by evidence.

## Output
- Classification of the inspection pair (direct, indirect, disconnected) before the button press.
- Updated track map state after the toggle operation.
