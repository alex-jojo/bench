# Setup Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a remote attendees booking, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required by booking attributes (remote_attendees, breakout_groups, etc.).
2. Adjust device states to match policy: on if required by ≥2 attributes, off otherwise.
3. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-policy-based-on-booking-attributes**: Map attributes to device states (e.g., remote_attendees → devices a, b, d).
- **multi-select-mr09-r09**: Remote attendees require devices a, b, c to be on when presentation is true.
- **multi-select-mr09-r15**: Training and breakout groups require devices a, b, d to be on.

## Execution Checklist
- **Check initial states**: Devices a, b, d are already on (matches required states).
- **Verify other devices**: Ensure devices c, x, y are off (not required by attributes).
- **Call ready()**: If all required devices are on and others are off, confirm readiness.

## Cautions
- Only adjust devices explicitly required by attributes.
- Do not turn off devices that are initially correct and not required by attributes.
- If device states conflict with policy, re-evaluate attributes and adjust accordingly.

Current observations and environment feedback always override this skill.