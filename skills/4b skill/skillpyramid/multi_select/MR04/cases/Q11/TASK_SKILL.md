# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes (presentation, remote attendees, training, large meeting, breakout groups) and ensure all required devices are on while non-essential devices are off.

## Possible Strategies
1. Map booking attributes to device requirements using policy rules.
2. Apply device configuration based on up to two attributes per device.
3. Verify final state matches target configuration.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Attribute-device mapping and policy application.
- **multi-select-mr04-r16**: Remote attendees and presentation require devices a, b, c, d to be on.
- **multi-select-mr04-r09**: Large meeting requires device b to be on.
- **multi-select-mr04-r20**: Training, large meeting, and breakout groups require devices a, b, d, e, f to be on.

## Execution Checklist
1. **Check current device states**: Devices x and y are initially on but should be turned off.
2. **Turn off x and y**: These devices are not required by any attribute.
3. **Turn on required devices**:
   - a (projector for presentation and breakout groups)
   - b (video conferencing for remote attendees)
   - c (laptop/whiteboard for training)
   - d (group-specific device for breakout groups)
   - e (additional equipment for large meeting)
   - f (screen for presentation)
4. **Verify all required devices are on** and non-essential devices are off.
5. **Call ready()** once the final state matches the target configuration.

## Cautions
- Policy rules may override device catalogs; verify device states after each change.
- Devices not explicitly tied to attributes should not be toggled without evidence.
- If all switches start correct, the room can succeed with zero process points.
- Always confirm the final on-list matches the target configuration derived from attributes.