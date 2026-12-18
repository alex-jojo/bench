# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and presentation requirements, ensuring compliance with the fixed setup policy.

## Possible Strategies
1. Enable projector (c) for presentation
2. Enable lectern amplification (e) for presentation
3. Verify no other devices are required based on attribute values

## Retrieved Lessons
- Projector (c) is required when presentation = true
- Lectern amplification (e) is required when presentation = true or training = true
- Video conferencing terminal (d) is only required when remote_attendees = true
- Shared whiteboard link (f) is only required when breakout_groups = true
- Main lighting (a) and door occupancy sign (b) are only required for large meetings or training

## Execution Checklist
1. Check current attributes: presentation=true, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false
2. Enable projector (c) for presentation
3. Enable lectern amplification (e) for presentation
4. Confirm no other devices are required based on attribute values
5. Call ready() to finalize configuration

## Cautions
- Do not enable devices for attributes that are false (e.g., remote_attendees=false)
- Verify no additional devices are required beyond those explicitly tied to presentation
- Ensure no devices are left enabled that don't match the attribute-specific conditions

Current observations and environment feedback always override this skill.