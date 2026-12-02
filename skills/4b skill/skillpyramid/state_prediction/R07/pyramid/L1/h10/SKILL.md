---
name: state-prediction-r07-h10
description: |
  Predicts button press effects on track maps based on inspection pair states, delegating track toggling to a reusable skill.
---

# State Prediction - Track Map Button Effects

## Purpose
Predicts the outcome of button presses on track maps by analyzing the state (direct, indirect, disconnected) of inspection pair stations and delegating track toggling to a reusable skill.

## When to Use
- When evaluating the effect of button presses (K1, K2, K3) on track maps.
- When determining whether a track should be added or removed based on the current state of inspection pairs.

## Inputs / Expected Context
- Current track map state (which tracks are present).
- Inspection pair associated with the button press (AB, CD, BE).
- Previous track configuration before the button press.

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: inspection pair state | provides: track toggle action]
3. Determine the current state of the inspection pair's track:
   - If the track exists, remove it.
   - If the track does not exist, add it.
4. Update the track map with the toggled track.
5. Validate consistency between the button press's effect and the inspection pair's mapping, accounting for potential anomalies.

## Verification
- Confirm that the track between the inspection pair's stations is either added or removed based on its presence in the track map before the press.
- Ensure that the button press's effect aligns with the inspection pair's mapping, even when anomalies (e.g., modifying unrelated tracks) occur.

## Constraints / Guardrails
- The button press's effect depends on the current track map state and inspection pair configuration.
- Anomalies (e.g., adding DE instead of BE) may occur in some states, but the reusable skill handles contextual variations.
- The skill delegates track toggling to a dedicated reusable skill, preserving consistency across implementations.

## Output
- A predicted track map updated with the toggled track between the inspection pair's stations, based on the button press's effect.
