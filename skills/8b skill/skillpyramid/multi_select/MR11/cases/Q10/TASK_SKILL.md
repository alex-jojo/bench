# Meeting Room Device Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and enable room devices based on meeting attributes including training, remote attendees, breakout groups, and large meeting size.

## Possible Strategies
1. Evaluate the combination of `training = true`, `remote_attendees = true`, `breakout_groups = true`, and `large_meeting = true`
2. Use attribute-based device enablement rules from proven trajectories
3. Enable devices one at a time using the enable_device tool
4. Confirm room readiness with the ready() function

## Retrieved Lessons
- For training sessions with remote attendees and breakout groups, the required devices are:
  - Video conferencing terminal (d) for remote participation
  - Main lighting (a) for large groups
  - Door occupancy sign (b) for large meetings
  - Shared whiteboard link (f) for breakout groups
- These devices were confirmed in successful trajectories (R05, R06) when:
  - Training is active
  - Breakout groups are planned
  - Remote attendance is required
  - Large meeting size is confirmed
- Projector (c) and lectern amplification (e) are excluded due to:
  - No presentation (presentation = false)
  - Training sessions not requiring specialized audio equipment

## Execution Checklist
1. Enable video conferencing terminal (d) for remote attendees
2. Activate main lighting (a) to accommodate large group visibility
3. Display door occupancy sign (b) for large meeting management
4. Connect shared whiteboard link (f) to support breakout groups
5. Call ready() to confirm room configuration

## Cautions
- Do not enable projector (c) or lectern amplification (e) when presentation = false
- Verify that all devices are enabled before calling ready()
- Avoid enabling decorative lights (y) or background music (x) unless explicitly required
- This configuration assumes standard room conditions; adjust for venue-specific requirements

Current observations and environment feedback always override this skill.