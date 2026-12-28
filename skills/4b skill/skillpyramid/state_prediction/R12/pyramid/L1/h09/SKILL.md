---
name: state-prediction-r12-h09
description: |
  Predicts track map changes after button presses by delegating relationship-based track edits to a dedicated skill.
---

# State Prediction R12 H09

## Purpose
Predicts track map modifications based on pre-press relationships of inspection pairs using a reusable track edit mechanism.

## When to Use
When analyzing button press effects on track connectivity, particularly for inspection pairs (AB, CD, BE) requiring relationship-driven track adjustments.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state
- Button press action (K1, K2, K3)

## Workflow
[reuse skill: button-press-track-edit | when: inspection pair relationship | provides: track edit based on pre-press connectivity]
1. Identify the inspection pair and its pre-press relationship (direct/indirect/disconnected).
2. Delegate track edit decision to [reuse skill: button-press-track-edit | when: inspection pair relationship | provides: track edit based on pre-press connectivity].
3. Apply the resulting track edit to the map.
4. Verify the updated map reflects the desired connectivity.

## Verification
Confirm that the track map state matches the expected connectivity after applying the relationship-driven edit.

## Constraints / Guardrails
- Edits must strictly follow the pre-press relationship rules.
- No external factors influence the track edit decision.
- The edit must directly or indirectly connect the inspection pair stations.

## Output
Predicted track map state after applying the relationship-based track edit for the inspection pair.
