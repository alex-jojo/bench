# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting room based on attributes like presentation, remote attendance, and group size using a fixed setup policy.

## Possible Strategies
1. Use attribute-to-device mappings to identify required devices
2. Enable devices sequentially using enable_device()
3. Confirm room readiness with ready()

## Retrieved Lessons
- **attribute-to-device-mappings**: Presentation requires projector (c) and lectern amplification (e)
- **multi-select-mr07-r03**: Training/presentation requires c and e, but training is false here
- **multi-select-mr07-r07**: Device requirements are based on attributes, not names

## Execution Checklist
1. Check current observation: presentation=true, remote_attendees=false, training=false
2. Enable device c (Projector) - required for presentation
3. Enable device e (Lectern amplification) - required for presentation
4. Call ready() to confirm setup

## Cautions
- Do not enable devices for inactive attributes (large_meeting=false, breakout_groups=false)
- Verify against the fixed setup policy
- Training-related devices are not required when training=false

Current observations and environment feedback always override this skill.