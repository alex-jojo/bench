# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a training session with a large meeting size, ensuring devices are set according to the venue's policy.

## Possible Strategies
1. Identify devices required by the booking attributes (training: true, large_meeting: true, breakout_groups: false).
2. Apply the policy to activate/deactivate switches based on the booking's attributes.
3. Verify final state aligns with attribute requirements and policy constraints.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Maps attributes to device states using policy rules.
- **multi-select-mr04-r20**: Devices a, b, c, d, f are on for training: true, large_meeting: true, breakout_groups: true. However, since breakout_groups is false, only devices required by training and large_meeting are considered.
- **multi-select-mr04-r12**: Devices a, b, d are on for training: true, large_meeting: false, breakout_groups: false. Adjust for large_meeting: true.

## Execution Checklist
1. **Check current device states**: Devices c, e, f, y are on.
2. **Determine required devices**: 
   - Training (true) and large_meeting (true) require devices a, b, d.
   - Devices c, e, f, y are not required and should be turned off.
3. **Adjust switches**:
   - Turn on devices a, b, d.
   - Turn off devices c, e, f, y.
4. **Confirm final state**: Devices a, b, d are on; c, e, f, y are off.
5. **Call ready()** when all required devices are on and others are off.

## Cautions
- Avoid over-configuring devices not tied to booking attributes.
- Verify device states after each adjustment to prevent redundant toggles.
- If all switches start correct, the room can succeed with zero process points.
- Current observations and environment feedback always override this skill.