---
name: state-prediction-r01-h07
description: |
  Provisional Skill for Instance with Reused Track Toggle Operation
---

# Provisional Skill for Instance

## Purpose
Apply track-toggle operation for inspection pairs while noting inconsistencies in observed behavior

## When to Use
When executing button presses (K1, K2, K3) that should toggle tracks between their assigned inspection pairs (AB, CD, BE) according to the inspection_pairs mapping

## Inputs / Expected Context
- Current track map state
- Button press (K1, K2, or K3)
- Inspection pair mapping (AB for K1, CD for K2, BE for K3)

## Workflow
1. For each button press:
   - [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]
2. Validate the resulting track map against expected outcomes

## Verification
- Confirm track toggling for inspection pairs (AB, CD, BE)
- Note discrepancies between expected and observed track changes:
  - K1 (AB) inconsistently affects AE instead of AB
  - K3 (BE) unexpectedly modifies DE instead of BE
  - K2 (CD) adds AD when CD is disconnected

## Constraints / Guardrails
- Inspection pair mapping may not align with actual track modifications (AB for K1, CD for K2, BE for K3)
- Unresolved cases: K1's AE toggling, K3's DE modification
- Requires further validation for generalizability beyond observed trajectory

## Output
Track map with inspection pair tracks toggled (as per toggle-inspection-pair-track) plus documentation of observed inconsistencies
