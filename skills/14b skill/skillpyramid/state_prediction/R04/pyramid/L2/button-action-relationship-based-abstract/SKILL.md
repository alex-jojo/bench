---
name: button-action-relationship-based-abstract
description: |
  Abstract pattern for predicting track edits based on inspection pair relationships.
---

# Button Action Based on Inspection Pair Relationship Pattern

## Purpose
Define the high-level schema for determining track modifications from button presses by evaluating the pre-press relationship (direct, indirect, disconnected) of the assigned inspection pair.

## When to Use
When analyzing how button presses modify tracks in a system where inspection pairs (AB, CD, BE) dictate the type of edit (add/remove/peripheral adjustment) based on connectivity state.

## Inputs / Expected Context
- Current track map state
- Button press (K1, K2, K3) with its assigned inspection pair
- Pre-press relationship between the inspection pair's stations (direct, indirect, disconnected)

## Workflow
1. **Evaluate the pre-press relationship** between the inspection pair's stations:
   - **Direct**: A direct track exists between the stations.
   - **Indirect**: Stations are connected via other stations but no direct track exists.
   - **Disconnected**: No path exists between the stations.

2. **Apply relationship-based modification rules**:
   - **Direct**: Remove the inspection pair's track (K2, K3) or modify peripheral tracks (K1).
   - **Disconnected**: Add the inspection pair's track (K1, K2) or add peripheral tracks (K3).
   - **Indirect**: Modify peripheral tracks to adjust connectivity (e.g., remove indirect path tracks, add new connections).

3. **Delegate to lower-level skills** for specific button/relationship combinations (e.g., K1 direct → add CE, K2 indirect → remove BD).

## Verification
- Confirm the pre-press relationship matches the observed state.
- Validate that the modification aligns with the relationship-based rule (e.g., direct → removal, disconnected → addition).
- Ensure peripheral adjustments for indirect relationships are contextually valid.

## Constraints / Guardrails
- Actions depend strictly on the inspection pair's relationship.
- Peripheral track modifications for indirect relationships may vary based on map configuration.
- No rule applies if the inspection pair is not defined for the button.

## Output
A generalized framework for predicting track edits based on inspection pair relationships, with specific implementations handled by lower-level skills.
