# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine device activation/deactivation states by evaluating combinations of booking attributes (e.g., breakout_groups, remote_attendees, training, large_meeting, presentation) against a fixed policy that maps attribute conditions to device states.

## Possible Strategies
1. **Attribute Mapping**: Use historical patterns to identify which devices should be on/off based on current booking attributes.
2. **Iterative Adjustment**: Set devices one at a time, verifying state changes and ensuring all required devices are on while others are off.
3. **Policy Validation**: Confirm readiness only when all policy-derived device states match the target configuration.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Provides abstract pattern for attribute-based device configuration, emphasizing up to two attributes per device.
- **multi-select-mr03-r09**: Indicates that when presentation and large_meeting are true, devices a, b, c, e should be on.
- **multi-select-mr03-r20**: Suggests that breakout_groups true requires x and y to be off.
- **multi-select-mr03-r19**: Indicates breakout_groups true requires a and e to be on, and large_meeting true requires d to be off.
- **multi-select-mr03-r03**: Highlights that training and breakout_groups true may require a, b, d to be on, but conflicts with other rules.

## Execution Checklist
1. **Parse Booking Attributes**: Confirm current attributes (breakout_groups: true, large_meeting: true, presentation: true, remote_attendees: true, training: true).
2. **Apply Policy Rules**:
   - **Turn off x and y**: Based on breakout_groups true (r20).
   - **Turn on a, b, c, e**: Based on presentation/large_meeting (r09) and breakout_groups (r19).
   - **Turn off d**: Based on large_meeting true (r19).
3. **Adjust Devices**:
   - Use `set_device(device, on)` for required devices (a, b, c, e).
   - Use `set_device(device, on)` for excluded devices (x, y, d) if they are initially on.
4. **Confirm Readiness**: Call `ready()` only when all required devices are on and others are off.

## Cautions
- **Conflicting Rules**: Some attributes (e.g., training and large_meeting) may produce conflicting device requirements. Prioritize rules derived from successful task outcomes (e.g., r19's reward for turning off d).
- **Incomplete Data**: Policy rules are inferred from limited historical data; verify assumptions with environment feedback.
- **Device Catalog**: Ensure all device IDs (a, b, c, d, e, f, x, y) are valid and match the room's physical setup.

Current observations and environment feedback always override this skill.