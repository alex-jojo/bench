# Meeting Room Setup Policy for Presentation Bookings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to a fixed setup policy that ties device states to booking attributes, with a focus on presentation requirements.

## Possible Strategies
1. Evaluate current booking attributes (presentation: true, remote_attendees: false, etc.)
2. Apply attribute-specific device rules from historical observations
3. Adjust devices incrementally to match target states
4. Confirm final configuration with ready() call

## Retrieved Lessons
- From **room-configuration-policy**: Device states are determined by evaluating combinations of booking attributes. Presentation true requires specific device configurations.
- From **multi-select-mr05-r09**: Device `a` must be on for presentations, `d` and `x` must be off when remote_attendees and breakout_groups are false.
- From **multi-select-mr05-r17**: Device `a` is on for presentations, `d` is on for remote_attendees (not applicable here), and `e` must be off when breakout_groups is false.

## Execution Checklist
1. Verify current booking attributes: presentation=true, remote_attendees=false, breakout_groups=false
2. Check current on-list: a, b, d, e are on
3. Apply rules:
   - Device `a` is already on (required for presentation)
   - Device `b` remains on (always required)
   - Device `d` must be turned off (remote_attendees=false and breakout_groups=false)
   - Device `e` must be turned off (breakout_groups=false)
4. Execute device changes:
   - Call `set_device("d", false)`
   - Call `set_device("e", false)`
5. Validate final state:
   - Confirm on-list contains only a and b
   - Call `ready()` when configuration matches target

## Cautions
- Assumes device `d` and `e` are not required for presentations when remote_attendees and breakout_groups are false
- Does not account for untested attribute combinations (e.g., presentation=true with other attributes)
- Single-episode observations may not confirm universal rules

Current observations and environment feedback always override this skill.