---
name: multi-select-mr06-r14
description: |
  Provisional Skill for Instance R14 with Reuse
---

# Provisional Skill for Instance R14 with Reuse

## Purpose
Delegate device enablement to the shared atomic skill `device-enablement-attributes` based on booking attributes, ensuring compliance with venue policy and attribute-driven device rules.

## When to Use
Triggered when booking attributes (`remote_attendees`, `presentation`, `breakout_groups`, `large_meeting`, `training`) are known and require specific device configurations.

## Inputs / Expected Context
- Booking attributes (`remote_attendees`, `presentation`, `breakout_groups`, `large_meeting`, `training`)
- Current device state (all devices start off)

## Workflow
1. [reuse skill: device-enablement-attributes | when: booking attributes are known | provides: device enablement based on attributes]
2. Confirm the on-list matches the exact set of enabled devices derived from the attributes.
3. Ensure no additional devices are enabled beyond those specified by the shared skill.

## Verification
- Ensure devices are enabled **only** when their corresponding attribute is true.
- Confirm the on-list matches the exact set of enabled devices derived from the attributes.
- Verify no extraneous devices (e.g., `x` for background music) are included unless explicitly required by attributes.

## Constraints / Guardrails
- This skill does not handle device disablement or interactions beyond the listed rules.
- Each device is enabled **only** when its specific attribute is true (e.g., `d` is never enabled when `remote_attendees` is false).
- Does not address untested scenarios (e.g., `a` for small meetings, `f` for non-breakout groups).

## Output
A complete on-list of enabled device IDs (`d`, `c`, `f`, `a`, `b`, `e`) matching the attributes, ready for final confirmation.
