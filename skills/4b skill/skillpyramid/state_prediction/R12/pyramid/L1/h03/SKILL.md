---
name: state-prediction-r12-h03
description: |
  Predicts track map changes based on button presses and pre-press relationships using a reusable track edit mechanism.
---

# State Prediction - H03

## Purpose
Applies track edits to achieve desired connectivity based on the pre-press relationship of inspection pairs, leveraging a reusable track edit skill.

## When to Use
When a button press requires adjusting track connectivity based on the current state of the inspection pair's relationship.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. For each button press (K1-AB, K2-CD, K3-BE):
   - Determine the inspection pair and pre-press relationship.
   - [reuse skill: button-press-track-edit | when: K1 (AB) | provides: track edit based on pre-press relationship]
   - [reuse skill: button-press-track-edit | when: K2 (CD) | provides: track edit based on pre-press relationship]
   - [reuse skill: button-press-track-edit | when: K3 (BE) | provides: track edit based on pre-press relationship]

2. Update the track map state with the applied edits from the reusable skill.

## Verification
Check if the track map state reflects the desired connectivity after the edits based on the pre-press relationships.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with the applied track edits based on the pre-press relationships of the inspection pairs.
