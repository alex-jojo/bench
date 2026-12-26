---
name: state-prediction-r11-h03
description: |
  Skill for Instance with track toggle delegation
---

# Skill for Instance

## Purpose
Execute button-press actions for track toggling using the shared inspection pair mechanism.

## When to Use
When performing button presses (K1, K2, K3) in the observed trajectory for state prediction tasks.

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, or K3)
- Inspection pair mapping (AB, CD, or BE)

## Workflow
1. Identify the button press (K1, K2, or K3) and its assigned inspection pair (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press for inspection pair | provides: toggle track between assigned stations]
3. Verify the final state matches the required goal (e.g., BE present in H03 step 6).

## Verification
Confirm the track between the inspection pair's stations has been toggled (removed if present, added if absent) and the trajectory achieves its goal.

## Constraints / Guardrails
- Relies on the shared track-toggle-inspection-pair skill for core functionality
- Unresolved cases (e.g., K3's indirect effects on CE/AC) require further testing
- Assumes consistent button-to-pair mapping as defined in inspection_pairs

## Output
Final track map state after executing the button press action, with the inspection pair's track toggled.
