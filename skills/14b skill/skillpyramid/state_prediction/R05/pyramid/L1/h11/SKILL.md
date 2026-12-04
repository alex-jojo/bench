---
name: state-prediction-r05-h11
description: |
  Provisional Skill for Instance H11 with track-toggle reuse
---

# Provisional Skill for Instance H11

## Purpose
Apply inspection pair track toggling logic to specific button press scenarios with context-aware adjustments

## When to Use
When executing button presses for inspection pairs (AB/CD/BE) in the specific states observed in trajectory H11

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB/CD/BE)
- Relationship classification of the pair (direct, indirect/disconnected)
- Specific state conditions from trajectory H11 (e.g., presence of other tracks)

## Workflow
1. [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: track toggle based on relationship state]
2. Apply trajectory-specific adjustments:
   - For K2 (CD) button press: If indirect connection via E, add BC instead of direct CD
   - For K3 (BE) button press: If disconnected, add CE instead of direct BE
   - For K1 (AB) button press: If direct connection, add DE instead of removing AB

## Verification
- Confirm track toggle via the shared skill
- Verify trajectory-specific overrides (BC/CE/DE additions) match observed behavior in H11
- Check for untested possibilities in alternate states

## Constraints / Guardrails
- This skill relies on the shared toggle logic but adds H11-specific overrides
- Overrides may not generalize to other states or trajectories
- Does not resolve ambiguities in indirect relationship handling
- Assumes specific track presence conditions from H11's observed states

## Output
- Updated track map with inspection pair track toggled and H11-specific overrides applied
