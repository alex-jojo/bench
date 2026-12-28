# Device Selection Based on Training Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a training session based on booking attributes and venue-specific policies.

## Possible Strategies
1. **Identify training-related devices**: Training sessions typically require a shared whiteboard link (f) for collaborative work.
2. **Check for presentation needs**: If presentation is true, a projector (c) may be required. However, in this case, presentation is false.
3. **Apply venue policies**: The venue's fixed setup policy may require additional devices like main lighting (a) or door occupancy sign (b), but these are not explicitly tied to the current attributes.

## Retrieved Lessons
- **Shared whiteboard link (f)** is required for training sessions, even if not explicitly mentioned in the request (as seen in historical examples).
- **Projector (c)** is required only if presentation is true, which is false in this case.
- **Main lighting (a)** and **door occupancy sign (b)** are not explicitly required by the current attributes.

## Execution Checklist
1. **Enable shared whiteboard link (f)**: Required for training sessions, even without a presentation.
2. **Confirm room readiness**: After enabling all required devices, call `ready()` to finalize the setup.

## Cautions
- **Policy adherence**: Always verify that devices are enabled based on the venue's fixed setup policy, not just the booking attributes.
- **Attribute dependencies**: If presentation or other attributes are true, additional devices may be required. In this case, only the shared whiteboard link (f) is needed.
- **Avoid unnecessary devices**: Do not enable devices like projector (c) or main lighting (a) unless explicitly required by the attributes or policy.

Current observations and environment feedback always override this skill.