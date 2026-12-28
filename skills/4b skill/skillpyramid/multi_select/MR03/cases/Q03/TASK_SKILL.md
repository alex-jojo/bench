# Setup Meeting Room for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a meeting with breakout groups and a presentation, ensuring all required equipment is activated and the room is confirmed ready.

## Possible Strategies
1. **Identify presentation needs**: Projector (c) is essential for visual content.
2. **Account for breakout groups**: Video conferencing terminal (d) may support communication during splits, though remote attendees are not present.
3. **Apply fixed setup policy**: Main lighting (a) and door occupancy sign (b) are universally required for any event.
4. **Exclude unnecessary devices**: Shared whiteboard link (f) and background music (x) are not needed for this setup.

## Retrieved Lessons
- **multi-select-mr03-r15**: Confirms that when presentation is true and remote_attendees is false, devices a, b, c, d are required.
- **multi-select-mr03-r01**: Highlights that large meetings (false) and breakout groups (true) do not override fixed requirements like main lighting (a) and door occupancy sign (b).

## Execution Checklist
1. **Enable Main lighting (a)**: Required by the fixed setup policy.
2. **Enable Door occupancy sign (b)**: Standard for any event, per venue policy.
3. **Enable Projector (c)**: Necessary for the presentation.
4. **Enable Video conferencing terminal (d)**: Supports breakout group communication, even without remote attendees.
5. **Call ready()**: Confirm the on-list contains exactly a, b, c, d.

## Cautions
- **Fixed policy assumptions**: Do not infer requirements beyond the given attributes (e.g., breakout groups do not mandate shared whiteboard link).
- **Unconfirmed needs**: Video conferencing terminal (d) is included based on breakout groups, but its necessity is not explicitly tied to any fact.
- **Avoid over-enablement**: Do not activate devices like shared whiteboard link (f) or background music (x) unless explicitly required by attributes.