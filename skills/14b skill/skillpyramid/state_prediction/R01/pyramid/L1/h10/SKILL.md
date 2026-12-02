---
name: state-prediction-r01-h10
description: |
  Skill for Inspection Pairs using toggle-inspection-pair-track
---

# Inspection Pair State Prediction

## Purpose
Predict track map changes after a button press by toggling the direct track between the button's assigned inspection pair using a reusable atomic operation.

## When to Use
When analyzing button presses (K1, K2, K3) and their effect on the track map based on the pre-press relationship (direct/indirect/disconnected) of the inspection pair.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair mapping (AB for K1, CD for K2, BE for K3)

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]
2. Evaluate the relationship (direct/indirect/disconnected) of the inspection pair before the press to determine the toggle action.
3. Apply the toggle operation as defined by the reused skill.

## Verification
- Confirm the direct track between the inspection pair is toggled (added if absent, removed if present) via the reused skill.
- Ensure no other tracks are modified as part of this operation.

## Constraints / Guardrails
- This skill relies on accurate inspection pair mappings (AB for K1, CD for K2, BE for K3).
- Unresolved cases involving side effects (e.g., unrelated track modifications) remain unexplained by this logic.

## Output
Track map with the direct track between the inspection pair toggled, consistent with the pre-press relationship state.
