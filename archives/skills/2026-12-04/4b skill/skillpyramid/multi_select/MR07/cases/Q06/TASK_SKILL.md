# Setup Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes: breakout groups (true) and remote attendees (true). Ensure required devices are on, non-required devices are off, and confirm readiness.

## Possible Strategies
1. Identify devices affected by breakout_groups and remote_attendees.
2. Set devices to required states based on policy rules.
3. Verify all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Maps attributes to device states (e.g., breakout_groups → devices a, b, d, e on; remote_attendees → devices a, b on).
- **multi-select-mr07-r08**: When breakout_groups is true, devices a, b, d, e must be on; f must be off.

## Execution Checklist
1. **Check device b**: If off, set to on (remote_attendees requires a and b on).
2. **Check device d**: If off, set to on (breakout_groups requires d on).
3. **Check device e**: If off, set to on (breakout_groups requires e on).
4. **Check device x**: If on, set to off (breakout_groups is true → x not required).
5. Call `ready()` when all required devices are on and others are off.

## Cautions
- Only adjust devices if they depend on current attributes (e.g., breakout_groups or remote_attendees).
- Avoid overwriting devices already in correct states (e.g., a is already on).
- If all switches start correct, call `ready()` immediately.

Current observations and environment feedback always override this skill.