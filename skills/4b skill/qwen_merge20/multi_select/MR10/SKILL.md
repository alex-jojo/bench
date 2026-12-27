

```markdown
# Skill: Required Devices for Training with Large Meeting, Remote Attendees, Breakout Groups, and Presentation

## Application Procedure
1. **Enable Main Lighting (a)**: Required for large meetings (true) to ensure adequate illumination.
2. **Enable Door Occupancy Sign (b)**: Per venue's fixed policy, always required for all bookings.
3. **Enable Projector (c)**: Required for training (true) and presentation (true) to support visual content.
4. **Enable Video Conferencing Terminal (d)**: Required for remote attendees (true) to accommodate remote participants.
5. **Enable Lectern Amplification (e)**: Required for training (true) and presentation (true) to support audio needs.
6. **Enable Shared Whiteboard Link (f)**: Required for breakout groups (true) to facilitate collaborative work.

## Conditional Rules
- **Large Meeting (true)**: Always enable **a (Main lighting)** for visibility in large spaces.
- **Remote Attendees (true)**: Always enable **d (Video conferencing terminal)** for remote participation.
- **Training (true)**: Enable **c (Projector)** and **e (Lectern amplification)** for presentation and training needs.
- **Breakout Groups (true)**: Enable **f (Shared whiteboard link)** for collaborative tools.
- **Presentation (true)**: Enable **c (Projector)** and **e (Lectern amplification)** for visual and audio support.

## Excluded Devices
- **Projector (c)**: Not required if presentation is false, but enabled here due to training and presentation.
- **Lectern Amplification (e)**: Not required if presentation is false, but enabled here due to training and presentation.
- **Door Occupancy Sign (b)**: Always required per fixed policy, not tied to attributes.
- **Background Music (x)**: Not required by any attribute.
- **Decorative Lights (y)**: Not required by any attribute.

## Unresolved Alternatives
- **Door Occupancy Sign (b)**: Required per fixed policy, but its necessity is not explicitly tied to attributes.
- **Shared Whiteboard Link (f)**: Required for breakout groups (true), but its necessity may depend on untested assumptions about collaborative tools.

## Policy Notes
- Devices are enabled based on up to two attributes. **a (Main lighting)** and **b (Door occupancy sign)** are always required per the venue’s fixed policy.
- The final on-list must include exactly **a, b, c, d, e, f**. Extra devices (e.g., x, y) cause failure.

## Conclusion
The required devices for this booking are **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)**. Confirm the room is ready with `ready()` after enabling all required devices.
```