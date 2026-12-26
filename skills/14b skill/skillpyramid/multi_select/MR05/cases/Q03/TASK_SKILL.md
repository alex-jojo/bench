# Meeting Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required devices for meetings with breakout groups and presentations, applying attribute-specific rules and reusing core lighting/occupancy when applicable.

## Possible Strategies
1. Identify required devices based on attributes (presentation, breakout_groups) using evidence from historical records and retrieved skills.
2. Enable devices sequentially according to policy, avoiding assumptions based on device names.
3. Confirm readiness with exact device set matching attribute requirements.

## Retrieved Lessons
- **multi-select-mr05-r02**: When `presentation = true`, **Projector (c)** is required.
- **multi-select-mr05-r16**: When `breakout_groups = true`, **Shared whiteboard link (f)** is required.
- **multi-select-mr05-r06**: Core lighting/occupancy (a, b) are only required when `large_meeting = true` (not applicable here).

## Execution Checklist
1. **Enable device `c` (Projector)**: Required for `presentation = true` (rewarded on first enable).
2. **Enable device `f` (Shared whiteboard link)**: Required for `breakout_groups = true` (rewarded on first enable).
3. **Confirm readiness**: Call `ready()` only after enabling exactly `c` and `f`. Extra or missing devices cause failure.

## Cautions
- Do not assume device requirements based on names (e.g., "video conferencing terminal" is not required here).
- Policy may differ from intuitive expectations (e.g., `large_meeting = false` means core lighting/occupancy are not required).
- Only enable devices explicitly justified by attribute-device mappings from evidence.

Current observations and environment feedback always override this skill.