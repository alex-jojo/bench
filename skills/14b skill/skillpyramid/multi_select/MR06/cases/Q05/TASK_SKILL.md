# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device-enablement-logic for meeting rooms based on booking attributes including remote attendees, presentations, breakout groups, large meetings, and training sessions.

## Possible Strategies
Evaluate booking attributes against predefined device requirements, enabling each required device once before confirming readiness through the `ready()` call.

## Retrieved Lessons
- **device-enablement-attributes** provides atomic device enablement based on specific booking attributes (e.g., remote_attendees → device d).
- **multi-select-mr06-r05** confirms that for remote_attendees = true, device d (video conferencing terminal) is required.
- **multi-select-mr06-r14** verifies that devices are enabled **only** when their corresponding attribute is true.
- **multi-select-mr06-r17** ensures no extraneous devices are enabled beyond those specified by the shared rule set.
- **multi-select-mr06-r19** validates that device enablement is strictly governed by attribute-to-device mappings.

## Execution Checklist
1. Check if `remote_attendees` is true → enable device `d` (Video conferencing terminal)
2. Confirm no other attributes are true (presentation, breakout_groups, large_meeting, training)
3. Ensure no other devices are enabled beyond `d`
4. Call `ready()` to confirm room readiness

## Cautions
- Do not assume device requirements based on names alone; follow the fixed setup policy strictly.
- Remote attendees require video conferencing terminal (d) but other devices depend on attribute combinations.
- Avoid enabling unnecessary devices to prevent failure.
- The on-list must match exactly the required devices identified by the setup policy.

Current observations and environment feedback always override this skill.