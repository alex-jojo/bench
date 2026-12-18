# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configures essential devices for training sessions with breakout groups, large meetings, and presentations, ensuring compliance with the venue's fixed setup policy.

## Possible Strategies
1. Enable main lighting (a) for visibility in training and large meetings
2. Activate door occupancy sign (b) for in-person training sessions
3. Power projector (c) for presentations and large meetings
4. Enable lectern amplification (e) for training sessions
5. Activate shared whiteboard link (f) for breakout groups
6. Exclude video conferencing terminal (d) when no remote attendees

## Retrieved Lessons
- **Main Lighting Requirement**: Always enable device `a` for training or large meetings
- **Breakout Group Configuration**: Enable device `f` when breakout groups are true
- **Presentation Requirements**: Enable device `c` for presentations and device `e` for training sessions
- **Exclusion Policy**: Device `d` is unnecessary when `remote_attendees = false`

## Execution Checklist
1. **Enable Main Lighting**: Call `enable_device("a")` for visibility in training/large meetings
2. **Activate Door Occupancy Sign**: Call `enable_device("b")` for in-person training
3. **Power Projector**: Call `enable_device("c")` for presentations and large meetings
4. **Enable Lectern Amplification**: Call `enable_device("e")` for training sessions
5. **Activate Whiteboard Link**: Call `enable_device("f")` for breakout groups
6. **Confirm Setup**: Call `ready()` to finalize the room configuration

## Cautions
- Avoid enabling device `d` when `remote_attendees = false`
- Verify all devices match the policy rules rather than their names
- No additional devices are required beyond the specified setup
- Ensure each device is enabled only once to avoid redundant calls

Current observations and environment feedback always override this skill.