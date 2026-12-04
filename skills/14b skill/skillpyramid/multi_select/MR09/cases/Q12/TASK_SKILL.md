# Remote Attendees Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Adjust devices for meetings with remote attendees according to the room setup policy and historical success patterns.

## Possible Strategies
1. Identify devices required for remote attendees based on booking attributes
2. Apply configuration rules from retrieved skills (specifically for remote_attendees=true)
3. Verify all devices match target states before finalizing

## Retrieved Lessons
- From `multi-select-mr09-r14`: When `remote_attendees` is true, device **y** must be turned on (observed in episode R14 failure when y was off)
- From `breakout-groups-configuration`: Device configuration patterns for meeting rooms (a/b on, d/x off when breakout_groups is true)
- From `multi-select-mr09-r17`: Handling remote attendee scenarios with device state adjustments

## Execution Checklist
1. Confirm `remote_attendees` is true in booking attributes
2. Check current on-list: [a, b, d] (from initial observation)
3. If device **y** is not in on-list:
   - Set device **y** to **on** using `set_device("y", true)`
4. Verify no other devices are on that should be off (based on policy and historical patterns)
5. Call `ready()` when all required devices are on and others are off

## Cautions
- Requires explicit device catalog mapping to determine required devices for remote attendees
- May need additional context for complex configurations involving multiple attributes
- Do not assume device states not explicitly mentioned in retrieved skills

Current observations and environment feedback always override this skill.