# Setup Meeting Room for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on the booking attributes, particularly when a presentation is planned. Ensure all required devices are on and unnecessary devices are off.

## Possible Strategies
1. **Identify Required Devices**: Based on the booking attributes, determine which devices must be on. For presentation, devices a and b are typically required.
2. **Adjust Device States**: Turn off devices that should be off based on the booking attributes (e.g., d and e when remote_attendees is false).
3. **Confirm Readiness**: Call `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **Presentation (true)**: Devices a and b are required for presentation.
- **Remote_attendees (false)**: Devices d and e should be off.
- **Training (false)**: No training-related devices are required.
- **Large_meeting (false)**: No large meeting-related devices are required.
- **Breakout_groups (false)**: No breakout group devices are needed.

## Execution Checklist
1. **Check Current State**: The initial on-list includes devices a, b, d, e. 
2. **Turn Off Unnecessary Devices**: 
   - Device d and e should be off because remote_attendees is false.
3. **Verify Required Devices**: Ensure a and b are on (already correct).
4. **Call ready()**: Confirm all required devices are on and others are off.

## Cautions
- Only adjust devices relevant to the booking attributes. Avoid changing devices not required by the policy.
- If all switches start correct, the room can succeed with zero process points.
- Current environment feedback always overrides this skill.