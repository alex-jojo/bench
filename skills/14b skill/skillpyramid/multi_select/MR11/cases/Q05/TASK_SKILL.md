# Device Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based device configuration for meetings with remote attendees (remote_attendees = true) using predefined rules.

## Possible Strategies
Evaluate session attributes and apply attribute-specific device activation rules. For this task, only remote_attendees is true, which triggers specific device requirements.

## Retrieved Lessons
- **device-configuration-attribute-based**: Provides the foundation for evaluating devices based on session attributes. Rules include enabling video conferencing terminal (d) when remote_attendees is true.
- **multi-select-mr11-r19**: Confirms that video conferencing terminal (d) is required for remote attendees.

## Execution Checklist
1. Verify session attributes: remote_attendees = true, others = false.
2. Apply attribute-specific rules:
   - remote_attendees → enable video conferencing terminal (d).
   - No other attributes are true, so no additional devices are required.
3. Enable device d using `enable_device("d")`.
4. Confirm the on-list contains only "d".
5. Call `ready()` to submit the final configuration.

## Cautions
- Do not assume device requirements based on device names (e.g., "main lighting" is not automatically required unless an attribute like large_meeting is true).
- Ensure no extra devices are enabled beyond what attributes dictate.
- Verify final configuration matches expected device set based on attributes.

Current observations and environment feedback always override this skill.