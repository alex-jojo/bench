---
name: state-prediction-r11-h05
description: |
  Skill for Trajectory H05 with track toggle reuse
---

# Skill for Trajectory H05

## Purpose
Execute track modifications for H05 trajectory while delegating core toggle logic to shared inspection pair handling.

## When to Use
For trajectory H05 when button presses require track modifications between inspection pairs (K1, K2, K3).

## Inputs / Expected Context
- Current track map state
- Button press action (K1, K2, K3)
- Inspection pair assignments (AB, CD, BE)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle inspection pair track]
2. Apply specific trajectory rules for H05:
   - For K1 (AB): Ensure AB track is removed if present
   - For K3 (BE): Ensure BE track is added if absent
   - For K2 (CD): Verify CD track state (inconsistencies noted)

## Verification
Confirm track changes match both shared toggle logic and H05-specific rules, noting discrepancies in K2/K3 behavior.

## Constraints / Guardrails
- Retains original inconsistencies (K3 affecting CE in step 2, K2 affecting AD instead of CD)
- Requires verification of both shared toggle results and H05-specific expectations

## Output
Track state after applying both shared toggle logic and H05-specific validation checks
