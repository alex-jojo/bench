---
name: multi-select-mr09-r02
description: |
  Provisional Skill for Instance R02 with breakout-groups reuse
---

### Provisional Skill for Instance R02

**Supported Rules:**
- **Device `a` should be off** when `remote_attendees` is true (observed in R02: `a` was turned off and earned a reward).
- **Device `f` should be on** when `training` is true and `large_meeting` is true (observed in R02: `f` was turned on and earned a reward).

**Applicability:**
These rules apply to bookings with `remote_attendees=true`, `training=true`, `large_meeting=true`, and `breakout_groups=true`. The `breakout_groups` configuration is delegated to the shared skill `breakout-groups-configuration`, while remaining conditions are handled directly.

**Unresolved Cases:**
- The final state (`b`, `d`, `f` on) did not achieve `task_success`, indicating other devices (e.g., `c`, `e`, or others) may be required or additional conditions may apply. No evidence rules out these possibilities.

## Workflow
1. Check if `remote_attendees` is true. If so, set device `a` to **off**.
2. Check if `training` and `large_meeting` are both true. If so, set device `f` to **on**.
3. [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device configuration]
4. Verify that all required devices are on and others are off.

## Verification
- Confirm device `a` is off if `remote_attendees` is true.
- Confirm device `f` is on if `training` and `large_meeting` are both true.
- Confirm devices `a` and `b` are on, and devices `d` and `x` are off when `breakout_groups` is true.
- Use `ready()` to finalize the configuration once all adjustments are made.
