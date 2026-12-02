# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to booking attributes (breakout_groups, presentation) and confirm readiness.

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Adjust devices to match policy rules (on for required attributes, off for others).
3. Confirm all required devices are on and others are off using `ready()`.

## Retrieved Lessons
- **Device Configuration Based on Booking Attributes**: Map attributes to device states (e.g., breakout_groups requires devices b and c to be on).
- **Provisional Skill (multi-select-mr05-r17)**: Devices are on if required by attributes (e.g., breakout_groups → b and c on; presentation → a and e on).
- **Provisional Skill (multi-select-mr05-r18)**: Devices are turned on/off based on attribute combinations (e.g., breakout_groups and presentation → a, b, c, e on).

## Execution Checklist
1. **Check breakout_groups (true)**: Ensure devices b and c are on. If c is off, turn it on.
2. **Check presentation (true)**: Ensure devices a and e are on. If already on, no action needed.
3. **Check remote_attendees (false) and large_meeting (false)**: Ensure devices d and f are off. If d is on, turn it off.
4. **Call ready()**: Confirm all required devices are on and others are off.

## Cautions
- Only adjust devices if they are not already in the correct state.
- Avoid redundant commands if all devices are already correctly configured.
- If task_success is false, re-evaluate device states based on policy rules.
- Always call `ready()` exactly once to finalize the configuration.