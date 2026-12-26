---
name: button-action-relationship-based
description: |
  Determine track edits based on the pre-press relationship of the inspection pair.
---

# Button Action Based on Inspection Pair Relationship

## Purpose
Predict the track modification resulting from a button press by analyzing the pre-press relationship (direct, indirect, disconnected) of the assigned inspection pair.

## When to Use
When a button press must be evaluated in the context of the current track map's connectivity between the inspection pair's stations.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, BE)
- Pre-press relationship between the inspection pair's stations (direct, indirect, disconnected)

## Workflow
1. **Determine the pre-press relationship** between the inspection pair's stations:
   - **Direct**: A direct track exists between the two stations.
   - **Indirect**: Stations are connected via other stations but no direct track exists.
   - **Disconnected**: No path exists between the two stations.

2. **Apply the rule based on the relationship**:
   - **Direct**: Remove the inspection pair's track.
   - **Disconnected**: Add the inspection pair's track.
   - **Indirect**: Modify a peripheral track to adjust connectivity (e.g., remove a path track or add a track to create an indirect connection).

## Verification
- Confirm the pre-press relationship matches the observed state.
- Verify the track modification aligns with the relationship-based rule (e.g., direct → removal, disconnected → addition, indirect → peripheral adjustment).

## Constraints / Guardrails
- The action depends strictly on the inspection pair's relationship.
- Peripheral track modifications for indirect relationships may vary based on the map's configuration.
- No rule applies if the inspection pair is not defined for the button.

## Output
A predicted track modification (add/remove) or peripheral adjustment based on the inspection pair's pre-press relationship.
