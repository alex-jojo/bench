# Device Setup for Presentation Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices for a presentation-focused meeting with in-person attendees, ensuring only necessary equipment is activated.

## Possible Strategies
1. **Identify required devices** based on the `presentation` attribute being true and other attributes being false.
2. **Enable the projector** (ID `c`) for the presentation.
3. **Confirm room readiness** with the `ready()` command.

## Retrieved Lessons
- **device-enablement-by-attribute**: Projector (`c`) is required when `presentation = true`. Video conferencing terminal (`d`) is required only if `remote_attendees = true`, which is false here. Main lighting (`a`) and door occupancy sign (`b`) are tied to `large_meeting`, which is false. Lectern amplification (`e`) is tied to `training`, which is false. Shared whiteboard link (`f`) is tied to `breakout_groups`, which is false.
- **multi-select-mr11-r09**: Confirms that `presentation = true` requires the projector (`c`), while `remote_attendees = false` excludes the video conferencing terminal (`d`). Training and breakout groups are not applicable here.

## Execution Checklist
- **Check `presentation` attribute**: Ensure it is set to `true`.
- **Enable projector (`c`)** using `enable_device("c")`.
- **Call `ready()`** to confirm the room is prepared.

## Cautions
- **Avoid enabling unnecessary devices** like `a`, `b`, `e`, or `f` as they are not required for this configuration.
- **Do not assume** additional requirements based on unobserved attributes (e.g., `large_meeting` or `training`).
- **Verify the final on-list** contains only `c` before calling `ready()`.

Current observations and environment feedback always override this skill.