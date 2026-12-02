# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with remote attendees, ensuring devices are set according to the venue's fixed setup policy.

## Possible Strategies
1. Confirm remote_attendees is true and other attributes (presentation, training, large_meeting, breakout_groups) are false.
2. Apply device policies based on the booking attributes:
   - Device 'a' should be on for remote attendees (observed in initial state).
   - Device 'x' should remain on unless breakout_groups is true (which it is not).
   - All other devices should be off unless required by specific attributes.
3. Verify the initial state matches the target configuration.

## Retrieved Lessons
- **Device 'a'**: Required for remote attendees (confirmed in multiple skills).
- **Device 'x'**: Should be on when breakout_groups is false (no action needed).
- **Other devices**: Should be off unless specified by attributes (e.g., 'f' or 'y' may require adjustments in other scenarios).

## Execution Checklist
- **Check remote_attendees**: Confirmed true in booking attributes.
- **Verify device 'a'**: Already on (no action needed).
- **Verify device 'x'**: Already on (no action needed).
- **Ensure all other devices are off**: Confirm devices not in initial on-list (e.g., 'b', 'c', 'd', 'f', 'y') are off.
- **Call ready()**: If initial state matches policy, confirm readiness.

## Cautions
- Policy depends on exact attribute combinations (e.g., training or large_meeting may alter device states).
- Initial observation states may already be correct (no need to modify 'a' or 'x').
- Device catalog relationships are implicit; assume 'a' and 'x' are valid IDs.

Current observations and environment feedback always override this skill.