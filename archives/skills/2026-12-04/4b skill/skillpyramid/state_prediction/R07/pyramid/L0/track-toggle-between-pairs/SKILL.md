---
name: track-toggle-between-pairs
description: |
  Toggles the presence of a track between two stations in the inspection pair based on the current state of the track map.
---

# Track Toggle Between Pairs

## Purpose
Toggles the presence of a track between two stations in the inspection pair (AB, CD, BE) based on the current state of the track map.

## When to Use
- When a button press (K1, K2, K3) is executed.
- When the inspection pair's track needs to be added or removed based on its current state.

## Inputs / Expected Context
- The current track map state (which tracks are present).
- The inspection pair associated with the button press (AB, CD, BE).

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. Check the current state of the track between the two stations in the inspection pair:
   - If the track exists, remove it.
   - If the track does not exist, add it.
3. Update the track map with the toggled track.

## Verification
- Confirm that the track between the inspection pair's stations is either added or removed based on its presence in the track map before the press.
- Ensure that the button press's effect is consistent with the inspection pair's mapping, even if other tracks are modified in some states.

## Constraints / Guardrails
- The button press's effect is context-sensitive and depends on the current state of the track map.
- The inspection pairs (AB, CD, BE) are the primary targets of the button press, though anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill assumes consistency in the button's effect unless contradicted by evidence.

## Output
- A track map updated with the toggled track between the inspection pair's stations.
