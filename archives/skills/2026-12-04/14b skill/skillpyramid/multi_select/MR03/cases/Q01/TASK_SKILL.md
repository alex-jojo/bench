# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices according to a fixed policy derived from booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) when all attributes are false.

## Possible Strategies
1. Evaluate booking attributes to determine device requirements.
2. Apply attribute-specific rules from historical data to adjust device states.
3. Confirm readiness when all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Provides pattern for evaluating device states based on booking attributes.
- **multi-select-mr03-r01**: When breakout_groups is false, devices d and x may remain on (as seen in initial state).
- **multi-select-mr03-r20**: When no attributes are active, devices a, b, d, e may be considered baseline and required.

## Execution Checklist
1. **Check initial state**: Devices a, b, d, e are on (matches baseline).
2. **Verify attribute conditions**: All booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
3. **Apply policy**: When no attributes are true, assume baseline devices (a, b, d, e) are required and others (c, f, x, y) are not.
4. **Confirm readiness**: Call `ready()` if current state matches target (a, b, d, e on; others off).

## Cautions
- The policy is fixed but not explicitly defined; rely on historical patterns.
- Do not assume device dependencies not specified in retrieved skills.
- If any device is incorrectly on/off, adjust it individually using `set_device()` before calling `ready()`.

Current observations and environment feedback always override this skill.