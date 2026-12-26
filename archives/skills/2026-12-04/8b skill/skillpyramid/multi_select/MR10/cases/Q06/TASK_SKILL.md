# Configure Breakout and Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups and remote attendees by ensuring required devices are on and others are off according to the venue's fixed setup policy.

## Possible Strategies
1. Ensure device 'b' is on for breakout groups (even without training)
2. Ensure device 'y' is off for breakout groups
3. Turn off device 'x' for remote attendees
4. Verify no other devices are active

## Retrieved Lessons
- **activate-a-b-deactivate-y**: Ensures 'a' and 'b' are on, 'y' is off for breakout groups (adapted for this scenario)
- **multi-select-mr10-r16**: Handles remote attendees by turning off 'x' and other devices

## Execution Checklist
1. **Check device 'b'**:
   - If off → `set_device("b", true)`
2. **Check device 'y'**:
   - If on → `set_device("y", false)`
3. **Check device 'x'**:
   - If on → `set_device("x", false)`
4. **Verify all other devices** are off (no action needed if already correct)
5. **Call `ready()`** when all required devices are on and others are off

## Cautions
- Assumes device 'a' is already on from initial observation (no action needed)
- 'x' must be turned off for remote attendees
- 'y' must be off for breakout groups
- No other devices should be active unless required by policy
- If all switches start correct, call `ready()` immediately

Current observations and environment feedback always override this skill.