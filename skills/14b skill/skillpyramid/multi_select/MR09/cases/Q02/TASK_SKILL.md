# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting room based on the booking profile, ensuring the correct devices are enabled according to the venue's fixed policy.

## Possible Strategies
Evaluate booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) against known rules from historical records and retrieved skills to determine required devices. Enable each required device sequentially, then confirm readiness.

## Retrieved Lessons
- **enable-video-conferencing-when-remote**: Enables device `d` (Video conferencing terminal) only when `remote_attendees` is true.
- **multi-select-mr09-r03**: Confirms that `c` (Projector) is required when `presentation` is true, even if `large_meeting` is false.
- **multi-select-mr09-r05**: Indicates `a` (Main lighting) is always required, but this was observed in training scenarios. For non-training contexts, its necessity is less clear.

## Execution Checklist
1. **Parse booking attributes** from the initial observation:
   - `presentation`: true
   - `remote_attendees`: false
   - `training`: false
   - `large_meeting`: false
   - `breakout_groups`: false

2. **Determine required devices** based on the policy and reference material:
   - **`c` (Projector)**: Required when `presentation` is true (confirmed in multi-select-mr09-r03).
   - **`a` (Main lighting)**: Uncertain, but not explicitly required in non-training scenarios without `large_meeting` being true.
   - **Other devices** (`d`, `b`, `e`, etc.): Not required based on current attributes.

3. **Enable required devices**:
   - Use `enable_device("c")` to activate the projector for the presentation.

4. **Confirm readiness**:
   - Use `ready()` after enabling all required devices to finalize the setup.

## Cautions
- Do not assume device requirements based on intuitive links (e.g., "presentation" might not always require a projector).
- The policy may require devices not directly tied to obvious attributes (e.g., `a` might be required in some cases even when `large_meeting` is false).
- Always verify against explicit rules in the reference material, not just attribute names.

Current observations and environment feedback always override this skill.