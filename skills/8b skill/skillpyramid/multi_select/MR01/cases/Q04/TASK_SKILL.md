# Meeting Room Configuration Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for bookings with presentation, remote attendees, and breakout groups using attribute-driven logic. Ensures required devices are on, unnecessary devices are off, and the room is confirmed ready.

## Possible Strategies
1. Identify required devices based on attributes (presentation, remote_attendees, breakout_groups)
2. Compare with current device states
3. Adjust switches one at a time using `set_device`
4. Confirm readiness with `ready()` when all required devices are on and others are off

## Retrieved Lessons
- **Presentation with Remote Attendees (r16)**: Requires devices a, b, c to be on; others (d, e, f, x) off
- **Breakout Groups (r18)**: Requires devices c and e to be off
- **Remote/Large Meeting with Breakout Groups (r05)**: Verifies devices c, d, e, f match policy rules for active attributes

## Execution Checklist
1. **Check Initial State**: Current devices on are a, b, d, e
2. **Activate Presentation Devices**: 
   - Ensure device `c` is on (required for presentation)
   - Confirm devices `d` and `e` are off (per breakout groups policy)
3. **Deactivate Unnecessary Devices**:
   - Turn off device `d` (not required for this configuration)
   - Ensure device `e` is off (required for breakout groups)
4. **Verify Final State**:
   - Confirm devices `a`, `b`, and `c` are on
   - Ensure devices `d` and `e` are off
   - Call `ready()` to confirm setup

## Cautions
- Conflicts between attributes (e.g., presentation vs. breakout groups) require prioritizing breakout groups due to its explicit policy requirements
- Avoid turning devices on/off unnecessarily to prevent process reward deductions
- Reserve one call for final `ready()` confirmation
- If all switches start correct, call `ready()` immediately

Current observations and environment feedback always override this skill.