---
name: state-prediction-r07-h02
description: |
  Predicts the track map state after a button press, using the track-toggle-between-pairs skill to handle inspection pair toggling.
---

# State Prediction for Button Presses

## Purpose
Predicts the track map state after a button press by analyzing the current state and applying track toggling rules for inspection pairs.

## When to Use
- When evaluating the effect of a button press (K1, K2, K3) on the track map.
- When determining the classification (direct, indirect, disconnected) of inspection pair stations.

## Inputs / Expected Context
- The current track map state (which tracks are present).
- The inspection pair associated with the button press (AB, CD, BE).
- The button press action (add/remove track).

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: inspection pair track needs toggling | provides: toggles track presence between inspection pair stations]
3. Check the classification of the inspection pair stations:
   - If the track exists, classify as "direct".
   - If no direct track but an indirect path exists, classify as "indirect".
   - If no path exists, classify as "disconnected".
4. Update the track map with the toggled track based on the button press.

## Verification
- Confirm that the track between the inspection pair's stations is toggled as per the track-toggle-between-pairs skill.
- Validate that the classification (direct/indirect/disconnected) aligns with the updated track map.
- Ensure consistency in button press effects across different map states.

## Constraints / Guardrails
- The track-toggle-between-pairs skill handles all inspection pair toggling logic.
- The classification rules apply only to the inspection pair stations, not other tracks.
- The skill assumes the track-toggle-between-pairs skill behaves as described in its documentation.

## Output
- A predicted track map state after the button press, including updated tracks and classifications for inspection pairs.
