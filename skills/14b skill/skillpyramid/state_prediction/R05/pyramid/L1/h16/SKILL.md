---
name: state-prediction-r05-h16
description: |
  Apply track toggle delegation for inspection pair buttons with contextual anomalies
---

# Apply Inspection Pair Track Toggle with Contextual Anomalies

## Purpose
Execute track toggling for button presses on inspection pairs (AB/CD/BE) by delegating to the shared `toggle-inspection-pair-track` skill, while documenting observed anomalies in track modifications.

## When to Use
When handling button presses for K1 (AB), K2 (CD), or K3 (BE) in state prediction tasks where track toggling is required based on relationship state classification.

## Inputs / Expected Context
- Current track map state
- Button press event (K1/K2/K3)
- Relationship classification of the inspection pair (direct/indirect/disconnected)
- Historical evidence of potential secondary track modifications (BC, BD, DE)

## Workflow
1. Identify the button press and its assigned inspection pair (AB/CD/BE)
2. Determine the relationship state between the pair's stations
3. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: track toggle based on relationship state]
4. Log any observed secondary track modifications (e.g., BC, BD, DE) that deviate from the inspection pair's direct toggle logic

## Verification
- Confirm the inspection pair's track is toggled according to relationship state via the reused skill
- Document any unrelated track changes (BC, BD, DE) detected during execution
- Verify consistency with historical data patterns where applicable

## Constraints / Guardrails
- Does not handle secondary track modifications outside the inspection pair (BC, BD, DE)
- Assumes inspection pair mapping remains consistent with button assignments
- Retains documentation of anomalies observed in trajectory H16 for contextual reference

## Output
- Updated track map with inspection pair track toggled per relationship state
- Audit log of any unrelated track modifications detected during execution
