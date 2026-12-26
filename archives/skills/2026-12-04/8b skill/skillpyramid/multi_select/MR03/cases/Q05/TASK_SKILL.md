# Setup Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes and initial device states, ensuring all required devices are on and others are off for remote meetings.

## Possible Strategies
1. Check `remote_attendees` status to determine device requirements
2. Adjust device 'x' state based on remote attendance policy
3. Verify no other devices are active that shouldn't be
4. Confirm room readiness with `ready()` call

## Retrieved Lessons
- Device 'x' must be off when remote attendees are present (per policy rule 7)
- Device 'a' remains on as it's always required
- No other devices need adjustment for this configuration

## Execution Checklist
- Verify `remote_attendees` is true (current profile confirms this)
- Check device 'x' state: 
  - If on → call `set_device("x", false)`
  - If already off → skip
- Confirm no other devices are active (initial observation shows only 'a' and 'x' are on)
- Call `ready()` when all required devices are on and others are off

## Cautions
- Initial device states may already be correct (e.g., 'a' is always on)
- Policy prioritizes `large_meeting` over `remote_attendees` for conflicting devices
- Ensure only one `ready()` call is made at the end

Current observations and environment feedback always override this skill.