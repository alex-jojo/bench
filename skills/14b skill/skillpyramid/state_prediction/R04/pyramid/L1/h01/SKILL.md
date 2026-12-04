---
name: state-prediction-r04-h01
description: |
  Skill: Button Press Effects on Track Map with Shared Toggle Logic
---

# Button Press Effects on Track Map

## Purpose
Execute button press actions by toggling tracks between inspection pairs (AB/CD/BE) using a shared toggle mechanism, while documenting unconfirmed secondary effects.

## When to Use
When processing button presses (K1, K2, K3) that require toggling tracks between their assigned inspection pairs, with potential for untested secondary modifications.

## Inputs / Expected Context
- Current track map state
- Button press identifier (K1, K2, K3)
- Inspection pair relationship classification (direct/indirect/disconnected)

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle inspection pair track]
2. For K1 (AB): Confirm toggle action matches pre-press relationship state
3. For K3 (BE): Verify BE toggle and note potential AC addition when BE is absent
4. For K2 (CD): Execute toggle but flag inconsistent AB removal behavior as untested

## Verification
- Confirm inspection pair track is toggled (present ↔ absent)
- Note any unconfirmed secondary track modifications (CE/AC)
- Validate K2's CD toggle does not affect AB

## Constraints / Guardrails
- Does not handle secondary track modifications (CE/AC)
- K2's AB removal effect remains unconfirmed
- Relationship classification must be accurate for toggle logic
- Original skill's inconsistent behaviors are preserved as documentation

## Output
Track between inspection pair is toggled per relationship state, with documentation of unconfirmed secondary effects
