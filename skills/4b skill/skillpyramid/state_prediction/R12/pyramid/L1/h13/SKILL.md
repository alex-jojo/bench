---
name: state-prediction-r12-h13
description: |
  Predicts track map changes based on pre-press relationships for inspection pairs
---

# State Prediction for Inspection Pairs

## Purpose
Predicts track map modifications for inspection pairs based on pre-press connectivity relationships.

## When to Use
When analyzing button press effects on track connectivity for inspection pairs (AB, CD, BE).

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Determine the pre-press relationship of the inspection pair using [reuse skill: button-press-track-edit | when: pre-press relationship determined | provides: track edit based on relationship]
2. Apply the corresponding track edit as defined by the relationship:
   - Direct: Remove the direct track between the inspection pair stations
   - Indirect: Add a track to create a direct connection between the inspection pair stations
   - Disconnected: Add a track to connect the inspection pair stations directly or indirectly
3. Update the track map state with the applied edit

## Verification
Check if the track map state reflects the desired connectivity after the edit based on the pre-press relationship.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair
- No additional factors (e.g., other tracks) should influence the edit decision
- The edit must target a track that directly or indirectly connects the inspection pair stations

## Output
Modified track map state with the applied track edit based on the pre-press relationship of the inspection pair
