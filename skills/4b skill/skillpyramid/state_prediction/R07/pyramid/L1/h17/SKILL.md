---
name: state-prediction-r07-h17
description: |
  Predicts the state of inspection pair stations (AB, CD, BE) after a button press, considering track toggling based on current map state.
---

# State Prediction for Inspection Pairs

## Purpose
Predicts the state (direct, indirect, disconnected) of inspection pair stations after a button press, leveraging track toggling mechanics.

## When to Use
- When analyzing button press effects on inspection pair stations (AB, CD, BE).
- When verifying consistency between button actions and track map states.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks between stations).
- Inspection pair associated with the button press (AB, CD, BE).
- Button press action (K1, K2, K3).

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: button press (K1, K2, K3) | provides: toggles track between inspection pair stations]
3. Analyze the updated track map to determine the relationship between the inspection pair stations:
   - Direct: Track exists between the pair.
   - Indirect: Track does not exist but stations are connected via other tracks.
   - Disconnected: No track connects the pair or any intermediate stations.

## Verification
- Confirm that the track toggle operation (add/remove) aligns with the inspection pair's mapping.
- Validate that the resulting state (direct/indirect/disconnected) matches expected outcomes based on the track map after the press.
- Resolve discrepancies by cross-referencing trajectory data with documented button behavior.

## Constraints / Guardrails
- The track toggle operation depends on the current state of the track map.
- Inspection pairs (AB, CD, BE) are primary targets, though anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill assumes consistency in button effects unless contradicted by evidence.

## Output
- Predicted state (direct, indirect, disconnected) of the inspection pair stations after the button press.
- Updated track map reflecting the toggled track between the inspection pair stations.
