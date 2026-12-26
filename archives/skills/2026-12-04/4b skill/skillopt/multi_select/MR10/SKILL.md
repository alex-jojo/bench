

For each attribute (presentation, remote_attendees, training, large_meeting, breakout_groups), determine if it is true in the booking. For each true attribute, apply device-on rules from the catalog that match its defined behavior.

Only call ready when all required devices are on and all others are off. Verify this by comparing the final on-list to the target state derived from attributes.

Adjust devices based on initial state and target state determined by booking attributes. Turn on/off devices to match the required state for the booking.

When an attribute is true, ensure all devices associated with that attribute are on, even if they were already on. Do not turn off devices that are required by multiple attributes.
