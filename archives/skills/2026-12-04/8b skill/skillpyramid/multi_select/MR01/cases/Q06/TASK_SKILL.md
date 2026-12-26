# Attribute-Driven Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for bookings with remote attendees and breakout groups using attribute-driven logic. Ensure all required devices are on and others are off before confirming readiness.

## Possible Strategies
1. Evaluate booking attributes: remote_attendees: true, breakout_groups: true
2. Apply venue policy rules for these attributes
3. Sequentially adjust switches while verifying each change
4. Confirm final state matches target configuration

## Retrieved Lessons
- **multi-select-mr01-r18**: When breakout_groups is true, ensure devices c and e are off (observed failure pattern)
- **attribute-driven-device-configuration**: Use attribute-based rules for device states
- **multi-select-mr01-r11**: For remote_attendees: true, ensure devices b, d, e are on

## Execution Checklist
1. **Check current device states**: a, x are on; c, e are off (from initial observation)
2. **Activate remote_attendees requirements**:
   - Ensure device b is on (required for remote attendees)
   - Ensure device c is on (required for remote attendees)
3. **Verify breakout_groups requirements**:
   - Confirm device c is off (conflict resolution from observed failure pattern)
   - Ensure device e is off
4. **Deactivate non-essential devices**:
   - Turn off device d (not required for this configuration)
5. **Final verification**:
   - Call `ready()` when all required devices are on and others are off

## Cautions
- Initial device states may already match target configuration
- Conflicts between attributes (e.g., remote_attendees vs breakout_groups) require prioritization based on observed patterns
- Always verify device states after each adjustment
- Reserve one call to finish with `ready()`

Current observations and environment feedback always override this skill.