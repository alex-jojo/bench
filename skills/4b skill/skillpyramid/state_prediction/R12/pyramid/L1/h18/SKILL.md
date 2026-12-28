---
name: state-prediction-r12-h18
description: |
  Analyzes button press effects on track connectivity for inspection pairs (AB, CD, BE) based on pre-press relationship (direct/indirect/disconnected).
---

# State Prediction - H18

## Purpose
Identifies track edits resulting from button presses by analyzing pre-press relationships for inspection pairs.

## When to Use
When evaluating the impact of button presses (K1-AB, K2-CD, K3-BE) on track connectivity based on initial relationship states.

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Determine the pre-press relationship of the inspection pair (direct/indirect/disconnected).
2. [reuse skill: button-press-track-edit | when: inspection pair relationship determined | provides: track edit based on relationship]
3. Update the track map state with the applied track edit.

## Verification
Confirm that the track map state reflects the expected connectivity changes from the button press, aligned with the pre-press relationship.

## Constraints / Guardrails
- Reuse of button-press-track-edit ensures consistent track edit logic across scenarios.
- No manual overrides or additional factors influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Track map state modified by the applied track edit, reflecting the desired connectivity based on the pre-press relationship.
