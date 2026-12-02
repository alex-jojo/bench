# Room Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (breakout_groups and remote_attendees), ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required by breakout_groups and remote_attendees.
2. Adjust devices based on policy rules (at most two attributes per device).
3. Verify all required devices are on and others are off.

## Retrieved Lessons
- **Breakout_groups (true)** requires devices `e` to be on (from multi-select-mr01-r20).
- **Remote_attendees (true)** requires devices `a` and `c` to be on (from multi-select-mr01-r20).
- Devices not tied to attributes remain in their initial state (from room-setup-policy-based-on-booking-attributes).

## Execution Checklist
1. **Check device `c`**: If off, turn it on (required by remote_attendees).
2. **Check device `e`**: If off, turn it on (required by breakout_groups).
3. **Check device `x`**: If on, turn it off (not required by any attribute).
4. Call `ready()` when all required devices are on and others are off.

## Cautions
- Avoid over-applying policies for non-relevant attributes (e.g., training/presentation).
- Confirm device states match both booking attributes and current on-list.
- If `x` is not required, it should be off, even if initially on.