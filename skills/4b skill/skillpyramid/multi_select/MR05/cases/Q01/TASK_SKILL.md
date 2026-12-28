# Device Selection Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which devices to enable for a meeting based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) and venue policy.

## Possible Strategies
1. Evaluate each device against the booking attributes to determine if it is required.
2. Apply venue-specific policy rules to decide device enablement.
3. Enable only devices that meet the policy criteria.
4. Confirm readiness by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- Devices are required based on attribute-value combinations (e.g., presentation → projector).
- Venue policy may override attribute-based decisions (e.g., fixed setup for door occupancy sign).
- No device is required unless explicitly mandated by attributes or policy.

## Execution Checklist
- Check all booking attributes: presentation, remote_attendees, training, large_meeting, breakout_groups.
- For each device, determine if it is required by any true attribute or venue policy.
- Enable devices one at a time using `enable_device(device)`.
- Confirm readiness by calling `ready()` only after all required devices are enabled.

## Cautions
- Assume no device is required unless explicitly mandated by attributes.
- Venue policy may override attribute-based decisions.
- If all attributes are false, no devices should be enabled.
- Always validate the final on-list contains exactly the required devices before calling `ready()`.