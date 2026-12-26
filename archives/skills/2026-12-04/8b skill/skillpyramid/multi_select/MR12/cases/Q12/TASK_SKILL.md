# Configure Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a meeting with remote attendees, ensuring required devices are on and others are off based on booking attributes.

## Possible Strategies
1. Check remote_attendees flag to determine audio/visual requirements
2. Verify current device states against target configuration
3. Sequentially set required devices to target state
4. Confirm room readiness with final ready() call

## Retrieved Lessons
- Use booking attributes to determine device states
- Apply rules for remote_attendees: turn on a, d, f; turn off f, x
- Ensure all required devices are on and others are off

## Execution Checklist
1. **Check Current State**: 
   - Devices currently on: a, b, d
   - Devices currently off: f, x, y

2. **Apply Remote Attendees Rules**:
   - Turn on `a`, `d`, `f` (required for remote attendees)
   - Turn off `f`, `x` (conflicting rules resolved by prioritizing on-state for required devices)

3. **Adjust Devices**:
   - Turn off `b` (not required for remote attendees)
   - Turn on `f` (required but initially off)

4. **Final Verification**:
   - Confirm devices `a`, `d`, `f` are on
   - Confirm devices `b`, `x`, `y` are off
   - Call `ready()` when complete

## Cautions
- Assumes fixed policy rules not explicitly defined in context
- Requires accurate mapping between attributes and device requirements
- Conflicting rules (e.g., turning on/off same device) are resolved by prioritizing required states

Current observations and environment feedback always override this skill.