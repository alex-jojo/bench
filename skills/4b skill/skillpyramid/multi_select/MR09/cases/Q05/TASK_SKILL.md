# Setup Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a remote attendees booking by adjusting device states according to the venue's setup policy.

## Possible Strategies
1. Identify devices required by booking attributes (remote_attendees: true).
2. Apply the venue's policy to determine which devices should be on or off.
3. Adjust devices sequentially, verifying state changes.
4. Confirm all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-policy-based-on-booking-attributes**: Map attributes to device states (e.g., remote_attendees: true may require specific devices to be on/off).
- **multi-select-mr09-r15**: Remote_attendees: true may require devices like x to be off.

## Execution Checklist
- **Check device x**: If on, turn it off (as per policy for remote_attendees: true).
- **Verify other devices**: Ensure no other devices are on unless required by attributes.
- **Call ready()**: Once all required devices are on and others are off.

## Cautions
- Assume device mappings align with policy; override if environment feedback contradicts expected states.
- Do not assume device states unless explicitly confirmed by the policy or observation.
- If multiple devices are required, ensure they are adjusted sequentially to avoid conflicts.