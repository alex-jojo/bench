---
name: button-press-track-toggle-based-on-relationship
description: |
  Toggle track between inspection pair based on pre-press connectivity status
---

# Button Press Track Toggle Pattern

## Purpose
Define the procedural schema for how button presses modify tracks based on the pre-press relationship between the assigned station pair (AB, CD, or BE).

## When to Use
When a button is pressed and the system needs to determine whether to add or remove a track between the assigned pair (AB, CD, or BE) based on their pre-press connectivity status.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the pressed button (AB, CD, or BE)
- Connectivity status of the inspection pair (direct, indirect, or disconnected)

## Workflow
1. Determine the relationship between the inspection pair stations in the current state:
   - **Direct**: Track exists between the pair
   - **Indirect**: Stations are connected via other stations
   - **Disconnected**: No path exists between the pair
2. If the relationship is **direct**, remove the track between the pair.
3. If the relationship is **indirect** or **disconnected**, add a track between the pair.

## Verification
- Confirm the track modification matches the pre-press relationship:
  - **Direct → Track removed**
  - **Indirect/Disconnected → Track added**

## Constraints / Guardrails
- This rule applies **only to the assigned inspection pair** (AB, CD, or BE).
- Exceptions where non-assigned tracks are modified (e.g., BD instead of CD) are untested and require further validation.
- The rule assumes the system can **accurately determine the pre-press relationship** between the pair.

## Output
A track map where the assigned pair's track is toggled based on their pre-press connectivity status.
