# Meeting Room Setup for No Active Flags

This skill provides a structured approach to configuring a meeting room when no special features or requirements are indicated (all flags are false). It ensures compliance with the venue's fixed setup policy while minimizing unnecessary device activation.

## Purpose
Identify and enable the minimal set of devices required for a standard small in-person meeting without presentations, remote attendees, training, or breakout groups. Confirm room readiness through the `ready()` call.

## Possible Strategies
1. **Enable Main Lighting (a)**: Always required for basic room functionality.
2. **Enable Door Occupancy Sign (b)**: Indicates in-person attendance for the room.
3. **Avoid Non-Essential Devices**: Exclude projectors, video conferencing terminals, and other peripherals not tied to active flags.
4. **Confirm Readiness**: Use `ready()` after enabling required devices.

## Retrieved Lessons
- **Main Lighting (a)**: Always required for room readiness (confirmed by multiple trajectories).
- **Door Occupancy Sign (b)**: Required for in-person meetings (confirmed by successful setups).
- **Shared Whiteboard Link (f)**: Excluded due to `breakout_groups = false`.
- **Video Conferencing Terminal (d)**: Excluded due to `remote_attendees = false`.
- **Projector (c)**: Excluded due to `presentation = false` and `training = false`.

## Execution Checklist
1. **Enable Main Lighting (a)**: Use `enable_device("a")` to activate basic room lighting.
2. **Enable Door Occupancy Sign (b)**: Use `enable_device("b")` to signal in-person attendance.
3. **Verify Device Status**: Ensure only `a` and `b` are enabled (no extra devices).
4. **Confirm Readiness**: Call `ready()` to finalize the setup.

## Cautions
- **No Assumptions**: Avoid enabling devices based solely on their names; follow policy-defined requirements.
- **Minimalist Approach**: Only activate devices explicitly required by the policy for small in-person meetings.
- **No Extra Devices**: Ensure the final on-list contains only `a` and `b` to avoid setup failure.

Current observations and environment feedback always override this skill.