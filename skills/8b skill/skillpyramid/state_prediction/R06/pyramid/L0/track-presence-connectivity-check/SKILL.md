---
name: track-presence-connectivity-check
description: |
  Determines the relationship (direct, indirect, disconnected) between stations based on track presence and connectivity
---

# Track Presence and Connectivity Check

## Purpose
Evaluates the current relationship between two stations based on the presence of tracks and existing connectivity paths.

## When to Use
- Before pressing a button to classify the pre-press relationship of an inspection pair
- When determining if a track's presence or absence affects station connectivity

## Inputs / Expected Context
- Current set of tracks on the map
- Inspection pair of stations (e.g., "CD")

## Workflow
1. **Check Direct Track**: Verify if the track between the inspection pair exists in the current map.
   - If present → **Direct** relationship
   - If absent → Proceed to check for indirect paths
2. **Check Indirect Path**: If the direct track is absent, determine if stations are connected via other tracks:
   - If connected through other stations → **Indirect** relationship
   - If no alternative routes exist → **Disconnected** relationship

## Verification
- Confirm the classification matches the actual track state and connectivity
- Validate against observed trajectory data (e.g., initial state of CD being absent and disconnected)

## Constraints / Guardrails
- Only evaluates the inspection pair's relationship, not other tracks
- Assumes tracks are undirected (AB and BA are equivalent)
- Does not account for button press effects, only pre-press state

## Output
- "direct": Track exists between stations
- "indirect": No direct track, but connected via other tracks
- "disconnected": No track or path exists between stations

[reuse skill: track-presence-connectivity-check | when: pre-press relationship evaluation | provides: standardized connectivity classification]
