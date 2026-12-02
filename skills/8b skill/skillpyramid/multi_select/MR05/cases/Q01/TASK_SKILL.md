# Meeting Room Setup Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes and device states when no flags are active, ensuring all required devices are on and others are off according to the fixed setup policy.

## Possible Strategies
1. Analyze booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine target device states.
2. Compare current device states with target states defined by the setup policy.
3. Adjust devices one at a time using the `set_device` tool.
4. Confirm readiness with `ready()` when all required devices are properly configured.

## Retrieved Lessons
- **device-configuration-breakout-groups**: When breakout_groups is true, ensure devices a and b are on, and d and x are off. This provides a baseline for device states.
- **room-setup-large-meeting-breakout-groups**: When large_meeting and breakout_groups are true, activate device c. This shows how to extend base configurations for additional attributes.
- **multi-select-mr05-r11**: When large_meeting and breakout_groups are true, deactivate devices f and y. This demonstrates how to handle additional device states for specific scenarios.

## Execution Checklist
1. **Check booking attributes**: Confirm all attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
2. **Verify initial device states**: 
   - Devices a, b, d, e are currently on.
   - No other devices are mentioned in the initial observation.
3. **Determine target states**:
   - Since no attributes are active, follow the default policy: 
     - Required devices: a and b (based on breakout_groups default rules).
     - Devices d and e should be off (as they are not required in the absence of active flags).
4. **Adjust devices**:
   - Use `set_device("d", false)` to turn off device d.
   - Use `set_device("e", false)` to turn off device e.
5. **Confirm final state**:
   - Ensure devices a and b are on.
   - Ensure devices d and e are off.
   - No other devices are on.
6. **Call `ready()`** when all required devices are properly configured.

## Cautions
- **Default assumptions**: The policy assumes no active flags mean minimal configuration. If attributes are later activated, additional steps may be required.
- **Device state conflicts**: If initial device states conflict with the target configuration, adjust them one at a time using `set_device`.
- **No override for correct states**: If a device is already in the correct state, do not toggle it.
- **Limited reference material**: The retrieved skills focus on scenarios with active flags. For no flags, rely on the default policy inferred from breakout_groups rules.

Current observations and environment feedback always override this skill.