---
name: state-prediction-r08-h16
description: |
  Skill for Inspection Pairs in Trajectory H16 with shared toggle logic
---

# Button Toggle Inspection Pair Track (H16 Adaptation)

## Purpose
Apply the shared inspection pair toggle logic to H16 trajectory observations while preserving contextual anomalies

## When to Use
When analyzing H16 trajectory steps involving button presses (K1, K2, K3) and their effects on track connectivity

## Inputs / Expected Context
- The current track map state
- The inspection pair assigned to the pressed button (AB, CD, or BE)
- The connectivity status of the inspection pair (direct, indirect, or disconnected)
- Observed anomalies from H16 trajectory (e.g., K2 adding AC instead of CD)

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track]
2. Apply the core toggle logic from the shared skill to the inspection pair
3. Note any observed anomalies where the button affects tracks outside the inspection pair (e.g., K1 modifying BD, K3 modifying AD)

## Verification
- Confirm the inspection pair's track is toggled as per shared skill rules
- Document any deviations from expected behavior as unresolved cases

## Constraints / Guardrails
- The shared skill handles core toggle logic; anomalies are preserved as contextual observations
- Anomalies like K2 adding AC instead of CD are noted but not corrected
- This skill maintains H16-specific contextual details while reusing the core toggle capability

## Output
- Track state after button press (inspection pair toggled per shared logic)
- Documentation of observed anomalies from H16 trajectory
