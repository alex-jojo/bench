# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room by enabling required devices based on the meeting attributes and confirm room readiness.

## Possible Strategies
1. **Identify Required Devices**: 
   - Enable **Shared Whiteboard Link (f)** when `breakout_groups` is true.
   - Enable **Projector (c)** for presentations (`presentation` = true).
   - Enable **Main Lighting (a)** for visibility during presentations.
   - Enable **Door Occupancy Sign (b)** for in-person meetings (`remote_attendees` = false).

2. **Enable Devices Sequentially**: 
   - Use `enable_device(device)` for each required device one at a time.
   - Confirm room readiness with `ready()` after all devices are enabled.

## Retrieved Lessons
- **Shared Whiteboard Link (f)** is required for breakout groups (from `shared-whiteboard-link-for-breakout-groups`).
- **Projector (c)** and **Main Lighting (a)** are needed for presentations, even without training (inferred from catalog and presentation flag).
- **Door Occupancy Sign (b)** is required for in-person meetings (from `device-enablement-for-training-with-breakout-groups`).

## Execution Checklist
- **Check `breakout_groups`**: Enable `f` if true.
- **Check `presentation`**: Enable `c` and `a` if true.
- **Check `remote_attendees`**: Enable `b` if false.
- **Enable Devices**: Use `enable_device("f")`, `enable_device("c")`, `enable_device("a")`, and `enable_device("b")` as needed.
- **Confirm Readiness**: Call `ready()` after all required devices are enabled.

## Cautions
- **Avoid Assumptions**: Do not assume device requirements based solely on attribute names.
- **Follow Policy**: Strictly adhere to the fixed setup policy.
- **Verify Final List**: Ensure the `on` list contains exactly the required devices before calling `ready()`.

Current observations and environment feedback always override this skill.