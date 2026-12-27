# Device Assignment for Meeting Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on attributes: presentation, remote attendees, and breakout groups.

## Possible Strategies
1. **Fixed Setup Policy**: Always enable `b (Door occupancy sign)`.
2. **Attribute-Specific Rules**:
   - `presentation → c (Projector)`
   - `remote_attendees → d (Video conferencing terminal)`
   - `breakout_groups → f (Shared whiteboard link)`

## Retrieved Lessons
- **Fixed Policy**: `b` is always enabled.
- **Presentation**: Requires `c` for visual content.
- **Remote Attendees**: Requires `d` for virtual participation.
- **Breakout Groups**: Requires `f` for collaborative tools.

## Execution Checklist
1. **Enable `b`** (Door occupancy sign) per fixed policy.
2. **Enable `c`** (Projector) for presentation.
3. **Enable `d`** (Video conferencing terminal) for remote attendees.
4. **Enable `f`** (Shared whiteboard link) for breakout groups.
5. Call `ready()` after all required devices are enabled.

## Cautions
- Do not assume device requirements based on names alone.
- Verify against fixed policies and attribute combinations.
- Ensure no extra devices are enabled (e.g., `a`, `e`, `x`, `y`).
- If `ready()` is called prematurely, the task fails.