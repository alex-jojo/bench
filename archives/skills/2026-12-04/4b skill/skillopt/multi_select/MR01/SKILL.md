

For each device, if any of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are true, apply device rules based on their combination.

Before calling ready, verify all required devices are on and all others are off using the final on-list.

When an attribute (presentation, training, breakout_groups) is true, set the corresponding device to on.

If a device is initially on but not required by any attribute, turn it off.
