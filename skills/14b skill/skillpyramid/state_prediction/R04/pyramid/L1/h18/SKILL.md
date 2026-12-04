---
name: state-prediction-r04-h18
description: |
  Skill for Trajectory H18 with track toggle reuse and deviation tracking
---

# Skill for Trajectory H18

## Purpose
Execute button press actions using the track toggle inspection pair mechanism, while noting observed deviations from expected behavior.

## When to Use
When processing button presses (K1, K2, or K3) in trajectory H18, with focus on inspection pair track toggling and secondary effects.

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Inspection pair relationship classification (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle inspection pair track based on relationship]
2. For K2 (CD): Verify CD track state matches toggle logic (add if disconnected, remove if direct)
3. For K3 (BE): Note observed addition of DE instead of BE as an unresolved case
4. For K1 (AB): Document removal of AB and AD as an ambiguous behavior requiring further validation

## Verification
- Confirm inspection pair track is toggled per relationship classification
- Note any discrepancies between expected and observed secondary track modifications

## Constraints / Guardrails
- Does not handle secondary track modifications (e.g., DE addition, AD removal)
- Assumes inspection pair relationship classification accuracy
- Explicitly documents observed deviations from expected behavior

## Output
Track between inspection pair toggled per relationship state, with annotated secondary effects observed in trajectory execution
