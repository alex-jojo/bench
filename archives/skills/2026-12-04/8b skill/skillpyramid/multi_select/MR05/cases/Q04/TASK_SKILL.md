# Room Setup for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups, presentation, and remote attendees by adjusting device states according to the policy.

## Possible Strategies
1. **Apply breakout group rules**: Ensure devices `a` and `b` are on, and devices `d` and `x` are off.
2. **Handle presentation requirements**: Ensure device `a` (projector) is on.
3. **Support remote attendees**: Ensure device `d` (microphone) is on.
4. **Adjust for breakout groups**: Turn off device `e` (screen) when breakout groups are active.
5. **Verify final state**: Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Breakout Groups**: Devices `a` and `b` must be on; `d` and `x` must be off (from `device-configuration-breakout-groups`).
- **Presentation & Remote Attendees**: Device `a` (projector) is required for presentation, and device `d` (microphone) is required for remote attendees (from `multi-select-mr05-r17`).
- **Screen Handling**: Device `e` must be off when breakout groups are active (from `multi-select-mr05-r17`).

## Execution Checklist
1. **Check initial state**: Devices `a`, `b`, `d`, and `e` are on.  
2. **Turn off device `e`**: Device `e` must be off for breakout groups.  
3. **Verify device `d`**: Device `d` remains on for remote attendees (overrides breakout group rule).  
4. **Confirm device `a` and `b`**: Already on, no action needed.  
5. **Ensure device `x` is off**: Already off, no action needed.  
6. **Call `ready()`**: All required devices are on, others are off.

## Cautions
- **Conflict Resolution**: Remote attendees (`remote_attendees = true`) override breakout group rules for device `d`.  
- **No Unnecessary Actions**: Avoid toggling devices already in the correct state.  
- **Final Verification**: Always confirm the final `on` list matches the target configuration before calling `ready()`.

Current observations and environment feedback always override this skill.