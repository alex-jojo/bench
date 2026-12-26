# Meeting Room Setup for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the fixed setup policy for large meetings (large_meeting=true), ensuring required devices are on and others are off.

## Possible Strategies
Evaluate each device's required state based on the booking attributes (specifically large_meeting=true) using patterns from retrieved skills, adjust devices to target states, and confirm readiness.

## Retrieved Lessons
- multi-select-mr11-r02: When large_meeting is true, device **b** must be on. If breakout_groups is false, device **d** must be off.
- multi-select-mr11-r07: When remote_attendees and large_meeting are both true, device **y** must be off. However, since remote_attendees is false in this case, this rule does not apply.
- multi-select-mr11-r17: When presentation, remote_attendees, and large_meeting are all true, certain devices are on. Since presentation and remote_attendees are false, this rule does not apply.

## Execution Checklist
1. **Check device states**: The initial on-list contains devices **c**, **e**, **f**, **y**.
2. **Apply large_meeting policy**:
   - Turn on **device b** (required for large_meeting).
   - Ensure **device d** is off (already off, no action needed).
   - Turn off **devices c, e, f, y** (not required for large_meeting and not explicitly mandated to stay on).
3. **Confirm readiness**: After adjusting devices, call `ready()` to confirm the room is set up correctly.

## Cautions
- Policy rules are inferred from retrieved skills rather than explicitly defined, so device states not explicitly required may be turned off.
- Device **y** is on initially, but there is no explicit rule requiring it to be on for large_meeting. It should be turned off unless a specific rule mandates it to stay on.
- Device **f** is on initially, but there is no explicit rule requiring it to be on for large_meeting. It should be turned off unless a specific rule mandates it to stay on.

Current observations and environment feedback always override this skill.