# Device Selection for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A framework for applying attribute-based rules and venue-fixed policies to select devices for a meeting with a presentation, leveraging the device-selection-logic skill for operational execution.

## Possible Strategies
- **Presentation (true)** requires **projector (c)** and **lectern amplification (e)** for audio-visual support.
- **Door occupancy sign (b)** is universally required for room status indication, regardless of attributes.
- **Main lighting (a)** is only required for large meetings (false in this case), so it is not included.
- **Video conferencing terminal (d)**, **shared whiteboard link (f)**, **background music (x)**, and **decorative lights (y)** are not required due to the absence of remote attendees, training, breakout groups, or large meetings.

## Retrieved Lessons
- **device-selection-pattern**: Use booking attributes to infer device needs. For a presentation, enable projector and lectern amplification.
- **multi-select-mr01-r17**: Prioritize presentation-related devices (projector, amplification) and always-on devices (door sign).

## Execution Checklist
1. **Enable projector (c)** for the presentation.
2. **Enable lectern amplification (e)** to support audio clarity during the presentation.
3. **Enable door occupancy sign (b)** as a fixed policy requirement.
4. Call `ready()` to confirm the room is ready with exactly the required devices.

## Cautions
- Avoid enabling devices for remote attendees or training when not required.
- Confirm all devices are necessary based on venue policy and attribute rules.
- Do not include devices like main lighting (a) unless explicitly required by attributes or policies.