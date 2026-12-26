# Room Setup When All Attributes Are False

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room when all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, ensuring devices remain in their initial state.

## Possible Strategies
1. Verify all booking attributes are false
2. Confirm existing devices are correctly on
3. Call ready() immediately if the initial state matches the target

## Retrieved Lessons
- When all attributes are false, no devices are required beyond the initial state (room-setup-policy-based-on-booking-attributes)
- Devices not tied to attributes remain in their initial state (room-setup-policy-based-on-booking-attributes)
- Policy allows for exceptions (room-setup-policy-based-on-booking-attributes)

## Execution Checklist
- [ ] Verify booking attributes are all false
- [ ] Check current device states match initial on-list
- [ ] Call ready() if no adjustments are needed

## Cautions
- Assumes no conflicting device requirements beyond the initial state
- Does not require any device adjustments when attributes are all false
- Current observations and environment feedback always override this skill