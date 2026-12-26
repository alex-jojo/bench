# Training Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which devices to enable for a training session based on session attributes and the fixed setup policy.

## Possible Strategies
Evaluate session attributes (training, presentation, remote_attendees, large_meeting, breakout_groups) and apply attribute-specific device activation rules. Use the device catalog to map attributes to devices.

## Retrieved Lessons
- **device-configuration-attribute-based**: Uses session attributes to determine device activation rules.
- **multi-select-mr11-r20**: Indicates main lighting (a) and door occupancy sign (b) may be required for training sessions.
- **multi-select-mr11-r14**: Confirms main lighting (a), door occupancy sign (b), and projector (c) are required for training with presentation.

## Execution Checklist
1. **Analyze session attributes**: Confirm training is true, presentation is false, remote_attendees is false, large_meeting is false, and breakout_groups is false.
2. **Apply attribute-based rules**:
   - **training**: Based on device-configuration-attribute-based, enable main lighting (a) and door occupancy sign (b) **only if** large_meeting is true. Since large_meeting is false, this rule does not apply.
   - **presentation**: False, so no devices (projector, lectern amplification) are required.
   - **remote_attendees**: False, so video conferencing terminal is not required.
   - **large_meeting**: False, so main lighting and door occupancy sign are not required.
   - **breakout_groups**: False, so shared whiteboard link is not required.
3. **Verify no other devices are required**: Based on the policy, no other devices are required for this configuration.
4. **Confirm room readiness**: Use `ready()` to submit the final on-list with no devices enabled.

## Cautions
- Do not assume device requirements based solely on device names (e.g., "main lighting" is not automatically required).
- Follow the setup policy strictly and use only the device-configuration-attribute-based rules for device activation.
- If additional attributes (e.g., presentation, breakout_groups) are true, re-evaluate device requirements accordingly.

Current observations and environment feedback always override this skill.