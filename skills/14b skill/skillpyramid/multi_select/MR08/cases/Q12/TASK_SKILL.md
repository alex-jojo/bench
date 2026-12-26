# Meeting Room Configuration for Breakout Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for training sessions with breakout groups, large meetings, presentations, and no remote attendees.

## Possible Strategies
Evaluate device requirements based on training, breakout groups, large meeting, and presentation attributes using historical patterns from retrieved skills. Enable required devices sequentially and confirm with ready().

## Retrieved Lessons
- **multi-select-mr08-r06** confirms e (Lectern amplification), c (Projector), f (Shared whiteboard link), and b (Door occupancy sign) are required for training with breakout groups. Main lighting a is always on.
- **multi-select-mr08-r14** validates f (Shared whiteboard link) for breakout groups and e (Lectern amplification) for training.
- **multi-select-mr08-r18** confirms a (Main lighting), b (Door occupancy sign), c (Projector), e (Lectern amplification) for large meetings with presentations.

## Execution Checklist
1. Enable **a (Main lighting)** - Always required for any session.
2. Enable **b (Door occupancy sign)** - Required for large meetings.
3. Enable **c (Projector)** - Required for presentations.
4. Enable **e (Lectern amplification)** - Required for training sessions.
5. Enable **f (Shared whiteboard link)** - Required for breakout groups.
6. Do not enable **d (Video conferencing terminal)** - Not needed when remote_attendees is false.
7. Confirm configuration with **ready()** after enabling all required devices.

## Cautions
Do not assume video conferencing is needed when remote_attendees is false. Verify each device against the fixed setup policy rather than attribute name matches. Avoid enabling devices not explicitly confirmed by historical evidence (e.g., x, y).

Current observations and environment feedback always override this skill.