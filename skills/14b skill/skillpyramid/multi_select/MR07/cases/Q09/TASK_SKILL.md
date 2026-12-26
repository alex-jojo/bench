# Meeting Attribute Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings based on attributes (training, large_meeting) using a policy-driven approach

## Possible Strategies
1. Enable main lighting as foundational requirement
2. Activate training-specific audio/visual devices
3. Confirm no unnecessary devices are enabled
4. Verify room readiness with final confirmation

## Retrieved Lessons
- Main lighting (a) is foundational for room readiness (enable-main-lighting-on-room-ready)
- Door occupancy sign (b) is required for large meetings (meeting-attribute-based-device-configuration)
- Lectern amplification (e) is required for training sessions (multi-select-mr07-r03)

## Execution Checklist
1. Enable device "a" (Main lighting) - Always required
2. Enable device "b" (Door occupancy sign) - Required when large_meeting = true
3. Enable device "e" (Lectern amplification) - Required when training = true
4. Confirm no extra devices are enabled
5. Call ready() when all required devices are enabled

## Cautions
- Do not assume device requirements based solely on device names
- Strictly follow attribute-based policy
- Avoid enabling devices for remote attendees or presentations when those attributes are false
- Only enable devices explicitly required by the current attribute set

Current observations and environment feedback always override this skill.