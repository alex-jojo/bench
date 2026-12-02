# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote_attendees: true, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required by remote_attendees and policy rules.
2. Turn off devices not required by any attribute.
3. Confirm all required devices are on and others are off.
4. Call `ready()` when complete.

## Retrieved Lessons
- **Remote attendees (true)** require devices like video conferencing (b), cameras (x), and microphones (y).
- **Policy**: Devices are on if required by up to two attributes. Only remote_attendees is true in this booking.
- **Initial on-list**: a, b, d, x, y. a and d are not required, so they should be turned off.

## Execution Checklist
1. **Check device a**: If not required by any attribute, turn it off.
2. **Check device d**: If not required by any attribute, turn it off.
3. **Ensure device b is on** (required for remote_attendees).
4. **Ensure device x is on** (camera for remote attendees).
5. **Ensure device y is on** (microphone for remote attendees).
6. Call `ready()` when all required devices are on and others are off.

## Cautions
- Only turn off devices not required by any attribute.
- Do not toggle devices that are already in the correct state.
- Confirm all required devices are on before calling `ready()`.
- The initial on-list may include devices not required for this booking, so verify each device's necessity.