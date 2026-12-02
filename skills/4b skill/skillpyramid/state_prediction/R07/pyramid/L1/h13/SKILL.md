---
name: state-prediction-r07-h13
description: |
  Predicts the classification (direct, indirect, disconnected) of an inspection pair (K3: BE) before a button press, using track toggle logic.
---

# State Prediction for K3: BE

## Purpose
Determine the classification of the inspection pair K3: BE (stations B and E) before a button press, based on the current track map state and track toggle operations.

## When to Use
- When analyzing the pre-press state of K3: BE.
- When evaluating the impact of a button press on the track map.

## Inputs / Expected Context
- Current track map state (which tracks are present).
- Inspection pair K3: BE (stations B and E).
- Track toggle logic for inspection pairs.

## Workflow
1. Identify the inspection pair K3: BE (stations B and E).
2. [reuse skill: track-toggle-between-pairs | when: K3 button press | provides: track state for BE]
3. Check the current state of the track between B and E:
   - If the track exists, classify as **direct**.
   - If the track does not exist, check for indirect connections via other stations (e.g., D via BD and DE).
4. Classify B and E as **indirect** if connected through other stations, or **disconnected** if no path exists.

## Verification
- Confirm that the track toggle logic correctly reflects the presence or absence of the BE track.
- Ensure that indirect connections (e.g., via D) are properly evaluated when the BE track is absent.

## Constraints / Guardrails
- The track toggle operation (track-toggle-between-pairs) only affects the inspection pair's track (BE), not other tracks.
- Indirect connections rely on existing tracks (e.g., BD, DE) that are not modified by the track toggle.
- The classification must account for both direct and indirect paths in the track map.

## Output
- Classification of K3: BE as **direct**, **indirect**, or **disconnected** before the button press.
