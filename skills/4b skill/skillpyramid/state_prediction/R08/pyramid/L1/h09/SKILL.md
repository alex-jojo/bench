---
name: state-prediction-r08-h09
description: |
  Predicts track map changes after pressing K3 (BE) by analyzing pre-press relationships and applying track edits via reusable relationship processing.
---

# State Prediction for Button K3 (BE)

## Purpose
Predicts the track map state after pressing K3 (BE) by analyzing pre-press relationships and applying track edits via reusable relationship processing.

## When to Use
When analyzing the pre-press relationship for K3 (BE) and determining whether to add or remove the BE track.

## Inputs / Expected Context
- Inspection pair (K3: BE)
- Pre-press track map state (e.g., AD, BD, etc.)

## Workflow
1. Determine the pre-press relationship for K3 (BE):
   [reuse skill: relationship-analyzer | when: inspecting BE | provides: determine relationship and apply edit]
2. Apply the determined action (remove or add) to the track map.
3. Validate the post-press state against the goal configuration.

## Verification
Confirm the track map reflects the correct edit (removal of BE if direct, addition if disconnected).

## Constraints / Guardrails
- Only applies to K3 (BE) when the pre-press relationship is direct.
- Preserves existing tracks unless explicitly modified.
- Assumes the relationship-analyzer correctly identifies and applies edit rules.

## Output
Updated track map after applying the button press action (either removal or addition of BE).
