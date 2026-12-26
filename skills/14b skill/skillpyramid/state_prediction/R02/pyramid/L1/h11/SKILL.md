---
name: state-prediction-r02-h11
description: |
  Provisional Skill: Button Press Effects from Trajectory H11
---

# Provisional Skill: Button Press Effects from Trajectory H11

## Purpose
Apply button-specific track modifications based on the pre-press relationship of the inspection pair (AB, CD, or BE) using a shared relationship-evaluation mechanism.

## When to Use
When executing button press actions (K1, K2, or K3) in the context of trajectory H11, where track edits depend on the connectivity state of the assigned inspection pair and H11-specific rules for edits.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)
- H11-specific rules mapping button/relationship to track edits:
  - K1 (AB): Add CD when AB is direct
  - K2 (CD): Remove CD when direct, remove AD when indirect
  - K3 (BE): Add DE when BE is indirect, add BE when disconnected

## Workflow
[reuse skill: track-edit-based-on-relationship | when: button press in H11 | provides: relationship-based track modification]
- Delegates to shared skill to evaluate inspection pair relationship and apply track edits based on H11-specific rules.

## Verification
- Confirm the shared skill correctly evaluates the inspection pair relationship.
- Verify the track edit matches H11-specific rules for the button and relationship.
- Ensure the edit was applied to the correct track as defined in H11's rules.

## Constraints / Guardrails
- Rules are limited to H11's observed states (e.g., K1 assumes AB is always direct).
- Unresolved cases (e.g., K2 when CD is disconnected) remain untested and unhandled.
- Does not generalize beyond trajectory H11.

## Output
A modified track map reflecting button press effects as observed in trajectory H11.
