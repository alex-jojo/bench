---
name: multi-select-mr06-r20
description: |
  Provisional Skill for Instance R20 with shared device-enablement logic
---

# Provisional Skill for Instance R20

## Purpose
Delegate device enablement to shared atomic logic while handling unresolved edge cases specific to this configuration

## When to Use
Triggered when `remote_attendees` is true and `presentation`/`training` are false, with potential need for `large_meeting` context

## Inputs / Expected Context
- Booking attributes (`remote_attendees`, `presentation`, `training`, `large_meeting`)
- Current device state (all devices start off)
- Unresolved context about `main lighting` (a) for `large_meeting`

## Workflow
1. [reuse skill: device-enablement-attributes | when: attribute checks | provides: device enablement based on booking attributes]
2. Monitor for unresolved edge case: if `large_meeting` is true but `main lighting` (a) remains unconfirmed, consider contextual verification

## Verification
- Confirm device `d` is enabled for `remote_attendees` via shared logic
- Verify no unintended devices are enabled (e.g., `f`, `b` remain off)
- Note: `main lighting` (a) status for `large_meeting` remains context-dependent

## Constraints / Guardrails
- Does not override shared logic for device enablement
- Maintains uncertainty about `main lighting` (a) for `large_meeting` as documented
- Avoids enabling `f` or `b` unless explicitly required by shared logic

## Output
Device state matching shared logic requirements with potential unresolved `main lighting` (a) status for `large_meeting` context
