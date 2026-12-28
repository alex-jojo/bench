---
name: state-prediction-r12-h12
description: |
  Predicts track map changes based on pre-press relationships for inspection pairs
---

# State Prediction - H12

## Purpose
Predicts track modifications for inspection pairs based on pre-press connectivity relationships.

## When to Use
When analyzing button press effects on track maps for inspection pairs (AB, CD, BE).

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Determine the pre-press relationship (direct/indirect/disconnected) of the inspection pair.
2. [reuse skill: button-press-track-edit | when: relationship determined | provides: track edit action]
3. Apply the track edit to achieve desired connectivity based on the pre-press relationship.
4. Update the track map state with the applied edit.

## Verification
Check if the track map state reflects the desired connectivity after the edit based on the pre-press relationship.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with the applied track edit based on the pre-press relationship of the inspection pair.
