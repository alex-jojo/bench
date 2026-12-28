---
name: state-prediction-r12-h16
description: |
  Predicts track map changes after a button press based on pre-press relationships of inspection pairs.
---

# State Prediction - H16

## Purpose
Predicts track modifications resulting from button presses by analyzing the pre-press relationship (direct/indirect/disconnected) of inspection pairs.

## When to Use
When evaluating the impact of button presses (K1-AB, K2-CD, K3-BE) on track connectivity based on the current state of inspection pairs.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. For each inspection pair (AB, CD, BE):
   - Determine the pre-press relationship (direct/indirect/disconnected).
   - [reuse skill: button-press-track-edit | when: inspection pair and pre-press relationship | provides: track edit]
2. Update the track map state with the applied edits.

## Verification
Confirm that the track map reflects the desired connectivity after applying the button press based on the pre-press relationship.

## Constraints / Guardrails
- Edits must follow the rules defined in the button-press-track-edit skill.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with applied track edits based on the pre-press relationship of the inspection pair.
