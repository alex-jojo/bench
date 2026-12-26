# Device Configuration for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based device setup for large training sessions (training=true, large_meeting=true, remote_attendees=false)

## Possible Strategies
Apply attribute-specific rules from device-configuration-attribute-based skill:
- large_meeting → enable main lighting (a) and door occupancy sign (b)
- training → enable main lighting (a) and door occupancy sign (b) when large_meeting is true
- exclude remote_attendees, breakout_groups, and presentation attributes

## Retrieved Lessons
- From device-configuration-attribute-based: Use strict attribute-based rules rather than device name assumptions
- From multi-select-mr11-r19: Training sessions with large groups require lighting and occupancy signs
- From multi-select-mr11-r01: Background music (x) and decorative lights (y) are not required for training sessions

## Execution Checklist
1. Enable device a (Main lighting) - Required by large_meeting attribute
2. Enable device b (Door occupancy sign) - Required by large_meeting attribute
3. Verify no other devices are enabled (exclude c, d, e, f, x, y)
4. Call ready() to confirm room readiness

## Cautions
- Do not assume device necessity based on device names (e.g., "lighting" ≠ automatic requirement)
- Follow strict attribute-based rules: only enable devices triggered by large_meeting and training attributes
- Avoid enabling devices for excluded attributes (remote_attendees, breakout_groups, presentation)
- Historical records show failures when enabling extra devices like x (background music) or y (decorative lights)

Current observations and environment feedback always override this skill.