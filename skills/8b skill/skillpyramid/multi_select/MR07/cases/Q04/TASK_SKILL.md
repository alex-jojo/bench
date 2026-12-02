# Meeting Room Setup with Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups, presentation, and remote attendees by ensuring required devices are on and others are off according to policy rules.

## Possible Strategies
1. Activate devices **a** and **b** for breakout groups (already on)
2. Ensure **c** is on for presentation/remote attendees
3. Turn off **e** if it's not required
4. Turn off **f** and **x** as they should be off
5. Confirm final state before calling `ready()`

## Retrieved Lessons
- **enable-devices-a-b-for-breakout-groups**: Ensures **a** and **b** are on for breakout groups (already satisfied)
- **multi-select-mr07-r16**: Requires **a**, **b**, **c**, **d** to be on when `presentation` and `remote_attendees` are true. Turns off **f** and **x**
- **multi-select-mr07-r05**: Specifies **d**, **e**, **f** should be on for remote attendees and large meetings (but large meeting is false here)

## Execution Checklist
- **Check if device c is on**: If not, turn it on
- **Check if device e is on**: If yes, turn it off (not required by any attribute)
- **Check if devices f or x are on**: If yes, turn them off
- **Verify final state**: All required devices (a, b, c, d) are on; others (e, f, x) are off
- **Call ready()** when all conditions are met

## Cautions
- Assumes device **c** is not already on (based on initial observation)
- Device **e** may be left on if required by other policies not covered here
- Always verify device states after each action due to potential initial state discrepancies
- Follows the policy that only required devices should be on; all others must be off

Current observations and environment feedback always override this skill.