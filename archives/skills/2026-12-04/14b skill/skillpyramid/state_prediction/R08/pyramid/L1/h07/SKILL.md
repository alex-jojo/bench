---
name: state-prediction-r08-h07
description: |
  Provisional Skill for Trajectory H07 with shared toggle logic
---

# Provisional Skill for Trajectory H07

## Purpose
Apply button press rules for track toggling using the shared inspection pair toggle capability, while noting observed inconsistencies in button behavior.

## When to Use
When analyzing button presses (K1, K2, K3) on track maps with inspection pairs AB, CD, or BE, particularly when anomalies in track modification are observed.

## Inputs / Expected Context
- Current track map state
- Pressed button (K1, K2, or K3)
- Inspection pair mapping (AB, CD, BE)
- Pre-press connectivity status of the inspection pair

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press occurs | provides: toggle inspection pair track based on connectivity]
2. Observe post-press map state
3. Note discrepancies between expected and actual track modifications (e.g., K2 adding DE instead of CD)

## Verification
- Confirm inspection pair track is toggled per the shared rule
- Document any deviations from expected behavior in verification notes

## Constraints / Guardrails
- Anomalies like K2 modifying non-inspection tracks (e.g., adding DE) remain unresolved but are acknowledged in verification
- Assumes inspection pair mapping remains consistent with {"K1": "AB", "K2": "CD", "K3": "BE"}

## Output
- Track map with inspection pair track toggled (if applicable)
- Verification notes documenting observed inconsistencies
