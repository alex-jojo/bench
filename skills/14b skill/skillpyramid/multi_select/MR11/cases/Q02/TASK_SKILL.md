# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on session attributes (presentation, remote_attendees, large_meeting, breakout_groups, training) using attribute-specific activation rules.

## Possible Strategies
Evaluate each session attribute and apply the corresponding device activation rules from the policy. Enable only the required devices and confirm readiness.

## Retrieved Lessons
- **device-configuration-attribute-based**: Provides core logic for mapping attributes to device requirements. Presentation requires projector (c) and lectern amplification (e).
- **multi-select-mr11-r10**: Confirms projector (c) is required when presentation is true, even without other attributes.

## Execution Checklist
1. Parse session attributes from booking profile:
   - presentation: true
   - remote_attendees: false
   - training: false
   - large_meeting: false
   - breakout_groups: false

2. Apply policy rules:
   - **presentation = true** → Enable projector (c) and lectern amplification (e)
   - **remote_attendees = false** → No video conferencing terminal (d)
   - **large_meeting = false** → No main lighting (a) or door occupancy sign (b)
   - **breakout_groups = false** → No shared whiteboard link (f)
   - **training = false** → No training-specific devices

3. Enable required devices:
   - enable_device("c")  // Projector
   - enable_device("e")  // Lectern amplification

4. Confirm readiness:
   - ready()

## Cautions
- Do not assume device requirements based solely on device names (e.g., "lighting" ≠ automatic requirement).
- Verify each device against policy rules rather than making intuitive assumptions.
- Ensure exactly the required devices are enabled (neither missing nor extra).

Current observations and environment feedback always override this skill.