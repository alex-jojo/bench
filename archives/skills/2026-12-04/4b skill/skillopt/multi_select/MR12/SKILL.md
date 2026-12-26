

If a device is required by any attribute (presentation, remote_attendees, training, large_meeting, breakout_groups), it must be set to on. Devices not required by any attribute must be set to off.

Only call ready when all required devices are on and others are off

For each device, determine required state by evaluating all five attributes according to the policy. Check all attributes for each device to ensure no required state is overlooked.

If large_meeting is true, set device 'd' to true
