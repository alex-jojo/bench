---
name: state-prediction-r07-h03
description: |
  Predicts track map changes from button presses by reusing the track toggle mechanism for inspection pairs (AB, CD, BE).
---

# State Prediction for Inspection Pair Toggles

## Purpose
Predicts track map modifications from button presses by delegating track toggling to the shared `track-toggle-between-pairs` skill for inspection pair stations.

## When to Use
- When analyzing button press effects on inspection pair tracks (AB, CD, BE).
- When resolving conflicts between trajectory evidence and inspection pair mappings.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks).
- Inspection pair associated with the button press (AB, CD, BE).
- Button press action (K1, K2, K3).

## Workflow
1. Identify the inspection pair for the button press (e.g., K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: button press | provides: track toggle for inspection pair]
3. Verify that the track between the inspection pair's stations is toggled based on its current state.
4. Update the track map with the resulting changes.
5. Resolve conflicts by cross-referencing trajectory evidence with the inspection pair mappings.

## Verification
- Confirm that the track between the inspection pair's stations is toggled (added/removed) based on its presence in the track map before the press.
- Ensure consistency with the inspection pair's mapping, even if other tracks are modified in some states.
- Validate that anomalies (e.g., modifying non-pair tracks) are addressed through context-sensitive logic.

## Constraints / Guardrails
- The button press's effect depends on the current state of the track map and inspection pair mappings.
- Inspection pairs (AB, CD, BE) are primary targets, but anomalies may occur in inconsistent states.
- The skill delegates to `track-toggle-between-pairs` for core toggling logic, preserving the shared capability.

## Output
- Updated track map with the toggled track between the inspection pair's stations.
- Resolved predictions for button press effects, accounting for trajectory conflicts and context-sensitive behavior.
