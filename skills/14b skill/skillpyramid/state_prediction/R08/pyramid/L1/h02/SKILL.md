---
name: state-prediction-r08-h02
description: |
  Skill for Trajectory H02 with button toggle delegation
---

# Button Toggle Delegation for Trajectory H02

## Purpose
Apply the button toggle inspection pair track rule to trajectory H02 while documenting observed inconsistencies.

## When to Use
When analyzing trajectory H02's button presses (K1, K2, K3) and their effects on the track map, using the core toggle rule but noting deviations.

## Inputs / Expected Context
- Current track map state
- Button press (K1, K2, or K3)
- Inspection pair mapping (AB, CD, BE)
- Connectivity status of the inspection pair

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track]
2. Apply the toggling rule to the inspection pair assigned to the pressed button (AB, CD, or BE).
3. Document any discrepancies where the actual track modification differs from the inspection pair (e.g., K2 adding DE instead of CD).

## Verification
- Confirm the inspection pair's track is toggled as per the shared rule.
- Note any deviations from expected behavior (e.g., K2 modifying DE instead of CD) as unresolved cases.

## Constraints / Guardrails
- Anomalies like K2 adding AC/DE or K3 adding CD instead of BE are noted but do not invalidate the core toggle rule.
- This skill explicitly delegates to the shared toggle rule while preserving trajectory-specific observations.

## Output
- Track map state after button press, with inspection pair track toggled (per shared rule) and observed deviations documented.
