# Meeting Room Configuration for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for sessions with breakout groups (`breakout_groups = true`) and remote attendees (`remote_attendees = true`) using attribute-specific activation rules.

## Possible Strategies
1. **Attribute Mapping**: Use session attributes to determine required devices per policy rules.
2. **Policy Compliance**: Follow explicit rules from historical records rather than intuitive assumptions.
3. **Verification**: Confirm the on-list matches required devices exactly before final submission.

## Retrieved Lessons
- **device-configuration-attribute-based**: Enables devices based on session attributes:
  - `remote_attendees = true` → enable `d` (Video conferencing terminal)
  - `breakout_groups = true` → enable `f` (Shared whiteboard link)
- **multi-select-mr11-r08**: Confirmed `f` (shared whiteboard) is required for breakout groups, and `d` (video conferencing) is required for remote attendees.

## Execution Checklist
1. **Evaluate Attributes**: Confirm `breakout_groups = true` and `remote_attendees = true` from booking data.
2. **Enable Required Devices**:
   - Call `enable_device("d")` (Video conferencing terminal) for remote attendees.
   - Call `enable_device("f")` (Shared whiteboard link) for breakout groups.
3. **Final Verification**:
   - Ensure the on-list contains exactly `["d", "f"]`.
   - Reserve one call for `ready()` to submit the configuration.

## Cautions
- **Do not assume device requirements based on names** (e.g., "main lighting" is not automatically required unless triggered by `large_meeting = true`).
- **Avoid extraneous devices**: Only enable `d` and `f` based on current attributes; other devices are not required here.
- **Single ready() call**: Reserve one call for final confirmation to avoid task failure.

Current observations and environment feedback always override this skill.