---
name: multi-select-mr06-r12
description: |
  Enable shared whiteboard link for breakout groups using atomic device rules
---

# Enable Shared Whiteboard for Breakout Groups

## Purpose
Delegate device enablement for breakout groups to a shared atomic skill that handles all attribute-based device rules

## When to Use
Triggered when `breakout_groups` is true in the booking request

## Inputs / Expected Context
- Booking attribute `breakout_groups = true`
- Access to the `device-enablement-attributes` skill

## Workflow
1. [reuse skill: device-enablement-attributes | when: breakout_groups = true | provides: Shared whiteboard link activation]
2. Confirm the on-list includes device `f` (Shared whiteboard link) as required by the reused skill

## Verification
- Ensure device `f` is enabled only when `breakout_groups` is true
- Verify no other devices are enabled through this skill (other attributes are handled by the shared skill)

## Constraints / Guardrails
- This skill only triggers the shared device rules for breakout groups
- Does not handle device disablement or other attributes directly
- Requires the `device-enablement-attributes` skill to be available

## Output
Device `f` (Shared whiteboard link) enabled in the on-list when `breakout_groups` is true, following the shared atomic rules
