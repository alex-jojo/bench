# Setup Meeting Room for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To enable the necessary devices for a meeting with breakout groups and a presentation, following the venue's fixed policies and attribute-based rules.

## Possible Strategies
1. Identify devices required for presentation (Projector, Lectern Amplification).
2. Identify devices required for breakout groups (Shared Whiteboard Link).
3. Include always-on devices per venue policy (Main Lighting, Door Occupancy Sign).
4. Validate the final device list against attributes and policies.

## Retrieved Lessons
- **Presentation (true)** requires **Projector (c)** and **Lectern Amplification (e)**.
- **Breakout Groups (true)** requires **Shared Whiteboard Link (f)**.
- **Venue Fixed Policy** includes **Main Lighting (a)** and **Door Occupancy Sign (b)** as always-on devices.
- **Lectern Amplification (e)** is required for presentation (true) and not excluded by any attribute.

## Execution Checklist
1. **Enable Main Lighting (a)** - Always-on per venue policy.
2. **Enable Door Occupancy Sign (b)** - Always-on per venue policy.
3. **Enable Projector (c)** - Required for presentation.
4. **Enable Lectern Amplification (e)** - Required for presentation.
5. **Enable Shared Whiteboard Link (f)** - Required for breakout groups.
6. Call `ready()` to confirm the room is ready.

## Cautions
- Only enable devices explicitly required by attributes or venue policy.
- Avoid unnecessary devices like Background Music (x) or Decorative Lights (y) unless required by attributes.
- Ensure all required devices are enabled and no extras are included.
- The final on-list must match the required devices exactly to avoid failure.