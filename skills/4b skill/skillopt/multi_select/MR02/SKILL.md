

For each device, evaluate required state based on up to two attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) as per policy. Do not toggle already correct devices.

Do not activate devices not explicitly required by the booking attributes, even if they are initially on.

When multiple attributes apply, prioritize the most specific combination in policy evaluation to determine device state.

Only call ready when all required devices are on and all others are off, verified against the final on-list after applying policy rules.
