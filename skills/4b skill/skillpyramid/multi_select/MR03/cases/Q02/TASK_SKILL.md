# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a presentation meeting with no remote attendees, training, or breakout groups.

## Possible Strategies
1. Identify devices required for presentation.
2. Turn off devices not required by the booking attributes.
3. Confirm all required devices are on and others are off.

## Retrieved Lessons
- Devices related to presentation (e.g., projectors, screens) should be on.
- Devices not related to the current booking attributes should be off.
- The initial on-list includes devices a, b, d, e, but only a, b, d are required for presentation.

## Execution Checklist
- Check if device a is on. If it is, leave it on (already on in initial observation).
- Check if device b is on. If it is, leave it on (already on in initial observation).
- Check if device d is on. If it is, leave it on (already on in initial observation).
- Check if device e is on. If it is, turn it off (e is not required by any attribute in this booking).
- Call ready() to confirm the room is set up correctly.

## Cautions
- Do not leave any device on that is not required by the booking attributes.
- Verify device catalog mappings to ensure correct device assignments.
- Current observations and environment feedback always override this skill.