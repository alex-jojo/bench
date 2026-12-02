# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes (breakout_groups, presentation) and ensure all required devices are on while others are off.

## Possible Strategies
1. Map booking attributes to device requirements using the policy.
2. Adjust devices sequentially to match the target state.
3. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Breakout groups (true)** and **presentation (true)** require devices a, b, d to be on.
- **Device e** is initially on but not required in this setup, so it should be turned off.
- Policy prioritizes attribute-based rules over initial states.

## Execution Checklist
1. **Check device e**: If it is on, turn it off using `set_device("e", false)`.
2. **Verify device states**: Ensure a, b, d are on (already correct) and e is off.
3. **Call `ready()`**: Confirm the room is ready when all required devices are on and others are off.

## Cautions
- Only turn off devices not required by any attributes (e.g., e).
- Do not toggle devices that are already in the correct state.
- Respect the call limit (12 total calls, including `ready()`).
- Current observations and environment feedback always override this skill.