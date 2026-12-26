# Room Setup for Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with breakout groups and presentation requirements, ensuring all required devices are on and others are off.

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Adjust device states based on policy rules (up to two attributes per device).
3. Confirm room readiness by calling ready() when all requirements are met.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Map booking attributes to device states using policy rules.
- **multi-select-mr04-r09**: Breakout groups and presentation require devices a, b, and e to be on.

## Execution Checklist
- **Check device d**: If it is on, turn it off (not required for breakout groups or presentation).
- **Verify device states**: Ensure a, b, e are on (required for breakout groups and presentation).
- **Call ready()**: Once all required devices are on and others are off.

## Cautions
- Only adjust devices explicitly tied to booking attributes (breakout_groups, presentation).
- Do not toggle devices without evidence of their necessity.
- If all switches start correct, call ready immediately.