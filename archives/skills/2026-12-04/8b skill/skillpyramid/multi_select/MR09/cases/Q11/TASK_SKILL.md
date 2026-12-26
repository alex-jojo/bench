# Room Setup for Large Training with Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for large training sessions with remote attendees and breakout groups by applying fixed setup policies based on booking attributes. Ensure all required devices are on and others are off before confirming readiness.

## Possible Strategies
1. Turn off device x (required when breakout_groups is true)
2. Turn off device y (required when training is true)
3. Turn on devices a and b (required when large_meeting, remote_attendees, and training are all true)
4. Turn off device f (required when large_meeting, remote_attendees, and training are all true)
5. Confirm all required devices are in the correct state and call ready()

## Retrieved Lessons
- When training=true and breakout_groups=true, devices x and y must be off (from multi-select-mr09-r20)
- When large_meeting=true, remote_attendees=true, and training=true, devices a and b must be on while device f must be off (from room-setup-large-training-remote)
- Device x must be off when breakout_groups=true (from device-x-off-breakout-groups)

## Execution Checklist
- [ ] Verify current device states (x,y are on)
- [ ] Set device x to off (required for breakout groups)
- [ ] Set device y to off (required for training)
- [ ] Check if devices a and b are on (required for large meeting/training/remote attendees)
- [ ] Set device a to on if not already
- [ ] Set device b to on if not already
- [ ] Set device f to off if not already
- [ ] Call ready() when all required devices are in correct state

## Cautions
- Initial device states (x,y) may already match target configuration
- Ensure no other devices are left on that shouldn't be (like device f)
- Verify all required devices are in correct state before calling ready()
- This policy assumes device catalog includes a,b,f,x,y
Current observations and environment feedback always override this skill.