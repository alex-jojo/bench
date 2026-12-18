# Setup Meeting Room for Training with Breakout Groups, Large Meeting, and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and enable devices for a training session with breakout groups, large meeting, and presentation requirements, then confirm room readiness.

## Possible Strategies
1. **Enable Main Lighting (a)**: Always required for visibility in large meetings and training sessions.
2. **Enable Door Occupancy Sign (b)**: Required for training sessions and large meetings to manage access.
3. **Enable Projector (c)**: Required for presentations and training sessions.
4. **Enable Lectern Amplification (e)**: Required for presentations and training sessions to ensure audio clarity.
5. **Enable Shared Whiteboard Link (f)**: Required for breakout groups to enable collaborative tools.
6. **Confirm Readiness**: Use `ready()` to finalize the setup once all required devices are enabled.

## Retrieved Lessons
- **Training + Presentation + Breakout Groups (r18)**: Requires `a`, `b`, `c`, `e`, `f`. Excludes `d` (no remote attendees) and `y` (ambiance not specified).
- **Large Meetings + Breakout Groups (r05)**: Confirms `b` and `f` are required for large groups and breakout sessions.
- **Training + Large Groups + Presentations (r10)**: Validates `a`, `c`, `e` as essential, but `b` and `f` are excluded in some cases. However, `breakout_groups = true` here necessitates `f`.

## Execution Checklist
1. **Enable Main Lighting (a)**: `enable_device("a")`
2. **Enable Door Occupancy Sign (b)**: `enable_device("b")`
3. **Enable Projector (c)**: `enable_device("c")`
4. **Enable Lectern Amplification (e)**: `enable_device("e")`
5. **Enable Shared Whiteboard Link (f)**: `enable_device("f")`
6. **Confirm Readiness**: `ready()`

## Cautions
- **No Remote Attendees**: Exclude `d` (Video Conferencing Terminal) as `remote_attendees = false`.
- **Breakout Groups Require Collaboration Tools**: Ensure `f` is enabled for group work.
- **Avoid Unnecessary Devices**: Do not enable `x` (Background Music) or `y` (Decorative Lights) unless explicitly required by the policy.
- **Fixed Policy**: Follow the venue’s fixed setup rules strictly; assumptions about device necessity must align with attribute-based requirements.

Current observations and environment feedback always override this skill.