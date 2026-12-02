# Device Setup for Presentation Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes, specifically when a presentation is planned and other attributes (training, large_meeting, breakout_groups, remote_attendees) are false.

## Possible Strategies
1. Identify devices required by the policy for presentation (true) and other false attributes.
2. Verify current on-list matches policy-derived target states.
3. Adjust devices sequentially, turning off any that are not required.
4. Call `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **Presentation (true)**: Devices a and b are typically required (as per policy).
- **Other attributes (false)**: Devices not tied to these attributes should be off.
- **Policy**: Devices are on if required by ≥2 attributes; off if not required by any.

## Execution Checklist
1. **Check current on-list**: Devices a, b, d, e are on.
2. **Determine required devices**:
   - **a** and **b** are on (required by presentation).
   - **d** and **e** are on but not required (since other attributes are false).
3. **Turn off devices d and e**:
   - Use `set_device("d", false)`.
   - Use `set_device("e", false)`.
4. **Verify state changes**:
   - Ensure devices d and e are off after toggling.
5. **Call `ready()`**:
   - Confirm all required devices (a, b) are on and others (d, e) are off.

## Cautions
- **Ambiguity in device requirements**: Some devices (e.g., d, e) may be required by untested attributes. If they remain on, the policy may require further adjustments.
- **Initial state overrides**: If a device was initially on but not required, it must be turned off.
- **Policy constraints**: Devices are governed by at most two attributes. Only presentation is active here, so other devices should be off.
- **Final check**: Ensure `ready()` is called only once after all adjustments are complete.