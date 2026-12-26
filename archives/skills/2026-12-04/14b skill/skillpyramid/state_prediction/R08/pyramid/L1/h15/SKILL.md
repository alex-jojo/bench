---
name: state-prediction-r08-h15
description: |
  Provisional Skill for Instance with Shared Toggle Logic
---

# Provisional Skill for Instance

## Purpose
Provisional skill for trajectory H15 that delegates track toggling to the shared button inspection pair logic

## When to Use
When analyzing button press effects in trajectory H15, specifically for K2 (CD) and K3 (BE) presses where track modifications deviate from expected inspection pair behavior

## Inputs / Expected Context
- The current track map state
- Button press action (K2 or K3)
- Inspection pair assignment (CD for K2, BE for K3)
- Pre-press connectivity status of the inspection pair

## Workflow
1. [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track]
2. Observe any additional track modifications that occur beyond the inspection pair toggle (noted as unresolved anomalies in H15 trajectory)
3. Document discrepancies between expected inspection pair toggle behavior and actual track changes observed in H15 steps 1-4

## Verification
- Confirm inspection pair track is toggled per shared logic
- Note any unexpected track modifications (e.g., K3 affecting AD/CD instead of BE, K2 affecting AC/DE instead of CD)

## Constraints / Guardrails
- Anomalies where button presses affect tracks outside the inspection pair (e.g., K3 modifying AD/CD, K2 modifying AC/DE) remain unresolved but are documented
- This skill now strictly follows the shared toggle logic while preserving observations of trajectory-specific deviations

## Output
- Inspection pair track toggled per shared logic
- Documentation of trajectory-specific anomalies in track modifications
