# Device Requirements for Training with No Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions without remote attendees, ensuring essential equipment for in-person instruction is enabled.

## Possible Strategies
1. Enable main lighting (a) as it is always required for visibility.
2. Enable lectern amplification (e) to ensure audio clarity for in-person training.
3. Exclude non-essential devices like projector (c), shared whiteboard link (f), and decorative lights (y) based on task attributes.
4. Confirm room readiness by calling the ready() function after enabling required devices.

## Retrieved Lessons
- **multi-select-mr08-r16** confirms that main lighting (a) and lectern amplification (e) are required for training sessions without remote attendees.
- **device-configuration-for-training-with-remote-attendees-and-breakout-groups** establishes that door occupancy sign (b) is always required, but this is overridden by the absence of remote attendees.
- **device-requirements-training-breakout-large** highlights that shared whiteboard link (f) is only required for breakout groups, which is false in this case.

## Execution Checklist
- **Enable device `a` (Main lighting)**: Always required for visibility.
- **Enable device `e` (Lectern amplification)**: Required for audio clarity in training sessions.
- **Exclude device `c` (Projector)**: Presentation is false, so no need for additional display equipment.
- **Exclude device `f` (Shared whiteboard link)**: Breakout groups are false, so collaboration tools are unnecessary.
- **Exclude device `x` (Background music) and `y` (Decorative lights)**: Historical task failures confirm these are not required.
- **Call ready()**: Final confirmation after enabling all required devices.

## Cautions
- Assumes no remote attendees (`remote_attendees = false`) and no breakout groups (`breakout_groups = false`). Adjustments may be needed for different session types.
- Does not include the video conferencing terminal (d) as remote attendees are explicitly false.
- Ensures no unnecessary devices are enabled to avoid task failure based on historical evidence.