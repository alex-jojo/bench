---
name: toggle-inspection-pair-track
description: |
  Toggles the track between the stations specified by the inspection pair.
---

# Toggle Inspection Pair Track

## Purpose
Provides the core functionality to toggle the track between the stations identified by the inspection pair.

## When to Use
When a button press is made, and the inspection pair is known. The inspection pair defines the stations whose track should be toggled.

## Inputs / Expected Context
- Inspection pair (e.g., "AB", "CD", "BE")
- Current state of the map (track presence)

## Workflow
1. Identify the inspection pair (e.g., "AB" for K1).
2. Check if the track between the two stations in the inspection pair exists in the current map.
3. If the track exists, remove it; if it does not exist, add it.
4. Update the map state to reflect the toggled track.

## Verification
- Confirm that the track between the inspection pair stations is present or absent based on the toggle action.
- Ensure no other tracks are modified outside the inspection pair.

## Constraints / Guardrails
- Only affects the track directly specified by the inspection pair.
- Does not handle indirect connections or other track modifications beyond the inspection pair.

## Output
The updated map state with the toggled track between the inspection pair stations.
