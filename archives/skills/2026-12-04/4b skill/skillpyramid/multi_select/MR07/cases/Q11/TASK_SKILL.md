# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes (breakout groups, large meeting, presentation, remote attendees, training) to ensure all required devices are on and others are off.

## Possible Strategies
1. Map each booking attribute to its required devices using the policy.
2. Adjust devices based on their current state and booking attributes.
3. Verify all required devices are on and non-required devices are off.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Maps attributes to devices (e.g., training → a, b, c; breakout groups → b, d, f).
- **multi-select-mr07-r20**: Confirms training + breakout groups require a, c, e (training) and b, d, f (breakout).
- **multi-select-mr07-r08**: Breakout groups (true) require b, d, f to be on; large meeting (true) may influence x/y states.

## Execution Checklist
1. **Check device x**: If on, turn it off (not required by any attribute).
2. **Check device y**: Ensure it is on (remote_attendees: true).
3. **Check devices a, b, c, d, e, f**: 
   - a, b, c, d, e, f must be on (training + breakout groups).
   - If any are off, turn them on.
4. **Call ready()**: Once all required devices are on and others are off.

## Cautions
- Only turn devices on if they are required by at most two attributes.
- Verify initial states match target configurations; avoid repeated toggles of already correct devices.
- If large_meeting is true, x and y may not be required, but initial observation shows y is on (remote_attendees: true).
- Always confirm the final on-list matches the booking attributes before calling ready().