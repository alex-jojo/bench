# Configure Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for remote meetings by ensuring required devices are on and others are off based on booking attributes.

## Possible Strategies
1. Turn off non-essential devices (e.g., x) when remote_attendees is true
2. Ensure core devices (a, b, c) are on for remote attendance
3. Verify final state matches policy requirements before calling ready()

## Retrieved Lessons
- attribute-driven-device-configuration: Remote_attendees requires a, b, c to be on
- multi-select-mr01-r16: Presentation with remote_attendees activates a, b, c and deactivates others
- multi-select-mr01-r08: Training sessions with remote attendees require specific device states

## Execution Checklist
1. Check current device states (initial on-list: a, x)
2. Turn off device x (not required for remote_attendees)
3. Verify device a is on (already on)
4. Turn on device b (required for remote attendance)
5. Turn on device c (required for remote attendance)
6. Call ready() to confirm all required devices are on and others are off

## Cautions
- Assumes fixed policy rules for remote_attendees
- May require overrides for unique device configurations
- Verify device states after each change using the updated on-list
- Reserve one call to finish with ready()

Current observations and environment feedback always override this skill.