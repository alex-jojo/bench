---
name: state-prediction-r01-h20
description: |
  Use toggle-inspection-pair-track to manage track toggling for assigned inspection pairs
---

# Toggle Inspection Pair Track (Delegated)

## Purpose
Delegate track toggling between assigned inspection pairs (AB, CD, BE) using the atomic toggle-inspection-pair-track operation.

## When to Use
When a button press (K1/K2/K3) requires toggling the direct track between its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair mapping (AB for K1, CD for K2, BE for K3)

## Workflow
[reuse skill: toggle-inspection-pair-track | when: button pressed (K1/K2/K3) | provides: toggle direct track between inspection pair]

## Verification
- Confirm the direct track between the inspection pair's stations is toggled (added if absent, removed if present) via the [toggle-inspection-pair-track] operation.
- Ensure no other tracks are modified.

## Constraints / Guardrails
- Only affects direct tracks between the inspection pair's stations.
- Assumes inspection pair mapping is accurate (AB for K1, CD for K2, BE for K3).
- Does not handle edge cases like typos in inspection pair assignments.

## Output
Track map with the direct track between the inspection pair's stations toggled.
