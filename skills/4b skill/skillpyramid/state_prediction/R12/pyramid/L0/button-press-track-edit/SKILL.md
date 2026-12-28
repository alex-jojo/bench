---
name: button-press-track-edit
description: |
  Adjusts track connectivity based on pre-press relationship (direct/indirect/disconnected) for inspection pairs to achieve desired connectivity.
---

# Button Press Track Edit

## Purpose
Applies track edits to achieve desired connectivity based on the pre-press relationship of inspection pairs.

## When to Use
When a button press requires adjusting track connectivity based on the current state of the inspection pair's relationship.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Determine the pre-press relationship of the inspection pair (direct/indirect/disconnected).
2. Apply the corresponding track edit:
   - Direct: Remove the direct track between the inspection pair stations.
   - Indirect: Add a track to create a direct connection between the inspection pair stations.
   - Disconnected: Add a track to connect the inspection pair stations directly or indirectly.
3. Update the track map state with the applied edit.

## Verification
Check if the track map state reflects the desired connectivity after the edit based on the pre-press relationship.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with the applied track edit based on the pre-press relationship of the inspection pair.
