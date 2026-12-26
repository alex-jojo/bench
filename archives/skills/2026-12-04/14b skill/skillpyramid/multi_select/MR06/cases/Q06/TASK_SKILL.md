# Breakout Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enforce room setup policy for breakout groups with remote attendees by configuring devices according to attribute combinations.

## Possible Strategies
1. Apply breakout group configuration rules based on attribute combinations
2. Ensure remote attendees requirements are met
3. Verify device states match policy before final confirmation

## Retrieved Lessons
- breakout-group-device-configuration provides base logic for breakout group device requirements
- multi-select-mr06-r05 defines rules for breakout groups with remote attendees and presentation
- multi-select-mr06-r20 includes rules for turning off x/y when large_meeting is false

## Execution Checklist
1. Check if large_meeting is false (current: false)
   - Turn off devices x and y if they are on
2. Verify remote_attendees is true (current: true)
   - No specific device requirements beyond breakout group rules
3. Apply breakout group configuration rules
   - Use breakout-group-device-configuration skill for attribute-specific device toggles
4. Confirm all required devices are on and prohibited devices are off
5. Call ready() when target state is achieved

## Cautions
- Only one device should be modified at a time
- Avoid overwriting initial correct states
- Ensure attribute combinations are correctly evaluated
- Verify final state matches policy before calling ready()

Current observations and environment feedback always override this skill.