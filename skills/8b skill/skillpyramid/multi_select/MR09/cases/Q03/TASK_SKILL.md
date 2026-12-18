# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and historical setup policies, ensuring all required devices are enabled before confirming readiness.

## Possible Strategies
1. Analyze meeting attributes (presentation, breakout groups, etc.) to determine device requirements
2. Enable devices sequentially based on priority and policy
3. Confirm room readiness with a final `ready()` call

## Retrieved Lessons
- **Presentation requires Projector (c)**: Historical records show `c` is rewarded when `presentation = true` (trajectory R13).
- **Breakout groups require Shared whiteboard link (f)**: Skill `device-configuration-training` explicitly links `f` to `breakout_groups = true`.
- **Avoid large-meeting defaults**: Since `large_meeting = false`, foundational devices `a` and `b` are not required.
- **No remote attendees**: Video conferencing terminal (`d`) is not needed despite being enabled in some trajectories.

## Execution Checklist
1. **Enable Projector (c)** for presentation (`presentation = true`)
2. **Enable Shared whiteboard link (f)** for breakout groups (`breakout_groups = true`)
3. Call `ready()` to confirm setup

## Cautions
- Do not enable unnecessary devices like `d` (Video conferencing terminal) without remote attendees
- Verify no extra devices are included in the final on-list
- The policy may require devices not directly linked to attribute names

Current observations and environment feedback always override this skill.