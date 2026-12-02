# Room Setup Policy for MR08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on booking attributes (presentation, remote_attendees, breakout_groups) and confirm readiness.

## Possible Strategies
1. Identify required devices using booking attributes
2. Verify device states match policy requirements
3. Call ready() when all required devices are on and others are off

## Retrieved Lessons
- **Presentation (true)** requires devices a (projector/microphone) and b (audio equipment)
- **Remote_attendees (true)** requires devices d and e (remote access)
- **Breakout_groups (true)** may require additional partitioning devices, but no such devices are in the initial on-list
- **Training (false)** and **large_meeting (false)** do not affect device states in this configuration

## Execution Checklist
1. Confirm required devices are on:
   - a (presentation)
   - b (presentation)
   - d (remote_attendees)
   - e (remote_attendees)
2. Ensure no unnecessary devices are on:
   - c (not required for current attributes)
   - f (explicitly off in policy)
3. Call ready() exactly once when all conditions are met

## Cautions
- Avoid over-applying attributes to single devices
- Confirm device states match policy rules
- Reserve exactly one ready() call
- If initial state matches target, call ready immediately
- Do not toggle devices that are already in correct state
- Verify device requirements are based on at most two attributes