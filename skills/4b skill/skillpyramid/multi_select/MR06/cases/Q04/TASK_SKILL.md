# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups, presentation, remote_attendees) to ensure the room is ready for the meeting.

## Possible Strategies
1. **Identify required devices**: Determine which devices are required by the booking attributes (breakout_groups, presentation, remote_attendees) and their combinations.
2. **Adjust device states**: Turn on devices required by the attributes and turn off others not required.
3. **Confirm readiness**: Call `ready()` when all required devices are on and non-required devices are off.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Maps attributes to device states based on policy rules.
- **multi-select-mr06-r09**: Breakout_groups requires devices a, b, c to be on.
- **multi-select-mr06-r16**: Presentation and remote_attendees require devices a, b, c, d to be on.

## Execution Checklist
1. **Check device states**:
   - **Device a**: Required by presentation and remote_attendees. Turn on if off.
   - **Device b**: Required by presentation and breakout_groups. Turn on if off.
   - **Device c**: Required by presentation and breakout_groups. Turn on if off.
   - **Device d**: Required by presentation and remote_attendees. Turn on if off.
   - **Device e**: Required by breakout_groups. Turn on if off.
   - **Device f**: Required by breakout_groups. Turn on if off.
2. **Turn off non-required devices**:
   - Devices not explicitly tied to the attributes (e.g., x, y) should be turned off.
3. **Call `ready()`**:
   - Confirm all required devices are on and non-required devices are off.

## Cautions
- Ensure no device is adjusted beyond two attributes.
- Verify initial states before making changes.
- If a device is not required by any two attributes, turn it off.
- Use the `set_device` tool to adjust states one at a time.
- Only call `ready()` when all required devices are on and others are off.