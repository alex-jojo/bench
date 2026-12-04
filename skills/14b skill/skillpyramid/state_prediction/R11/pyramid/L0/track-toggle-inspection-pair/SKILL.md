---
name: track-toggle-inspection-pair
description: |
  Toggle track presence between assigned inspection pair stations
---

# Track Toggle Inspection Pair

## Purpose
Toggle the presence of a direct track between two stations assigned to a button press (AB, CD, or BE). If the track exists, remove it; if absent, add it.

## When to Use
When a button press is performed for any of the inspection pairs (K1, K2, K3) and the goal is to flip the track's state between the assigned stations.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).
2. Check if a direct track exists between the pair:
   - If present, remove the track.
   - If absent, add the track.
3. Leave all other tracks unchanged.

## Verification
Confirm that the track between the inspection pair's stations has been flipped (removed if present, added if absent).

## Constraints / Guardrails
- Only affects the track between the assigned inspection pair stations (AB, CD, or BE).
- Does not consider indirect connections or other tracks.
- Assumes the same button and relationship always select the same edit.

## Output
The track between the inspection pair's stations is toggled (added or removed) based on its presence/absence in the current state.
