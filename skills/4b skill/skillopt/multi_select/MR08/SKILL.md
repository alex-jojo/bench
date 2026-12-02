

For each device, determine its required state based on up to two booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Adjust from initial state if needed.

Call ready() only when all required devices are on and all others are off.

Before calling ready(), verify final on-list exactly matches target state defined by booking attributes.

For each device, evaluate attributes to determine required state (e.g., breakout_groups → on for 'y') and leave unchanged if already on.
