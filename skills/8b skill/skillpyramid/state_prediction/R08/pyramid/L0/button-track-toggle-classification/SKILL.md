---
name: button-track-toggle-classification
description: |
  Determines track toggle and pre-press relationship (direct/indirect/disconnected) for inspection pairs via button presses.
---

# Button Track Toggle and Relationship Classification

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## When to Use
- When analyzing button press effects on track connectivity
- When determining pre-press relationships for inspection pairs
- When applying toggle rules to station pairs (AB, CD, BE)

## Inputs / Expected Context
- Current track map state (presence/absence of tracks)
- Inspection pair assignment for the button (K1: AB, K2: CD, K3: BE)
- Button press action (toggle operation)

## Workflow
1. **Identify Inspection Pair**: Determine the station pair (AB, CD, or BE) associated with the button.
2. **Check Track Presence**: 
   - If the inspection pair's track exists → **Direct** relationship
   - If the inspection pair's track does not exist:
     - If alternative routes exist → **Indirect** relationship
     - If no routes exist → **Disconnected** relationship
3. **Apply Toggle Rule**:
   - If track exists → remove it (transition to indirect/disconnected)
   - If track does not exist → add it (transition to direct)
4. **Update Map State**: Modify the track's presence and reclassify relationships for affected pairs.

## Verification
- Confirm the inspection pair's track is toggled (added/removed)
- Validate pre-press relationship classification matches track state and connectivity
- Ensure no unintended edits to non-inspection-pair tracks (per problem constraints)

## Constraints / Guardrails
- Only toggles the inspection pair's track (AB, CD, BE)
- Relationships are classified based on the inspection pair's track state, not other tracks
- Anomalies in trajectory data (e.g., K2 removing BC instead of CD) are considered untested edge cases
- Preserves the core rule: button presses toggle the inspection pair's track

## Output
- Updated track map state
- Pre-press relationship classification (direct/indirect/disconnected) for the inspection pair
- Post-press relationship classification (based on new track state)
