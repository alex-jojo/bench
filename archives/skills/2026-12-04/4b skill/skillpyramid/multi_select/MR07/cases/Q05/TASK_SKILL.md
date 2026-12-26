# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees and no breakout groups, ensuring devices are on/off according to the fixed setup policy.

## Possible Strategies
1. Identify devices required by remote_attendees (a, b) and ensure they are on.
2. Turn off devices not required by active attributes (x, f) when breakout_groups is false.
3. Confirm all required devices are on and others are off before calling ready().

## Retrieved Lessons
- **remote_attendees (true)** requires devices **a** and **b** to be on (from multi-select-mr07-r08).
- **breakout_groups (false)** requires device **x** to be off (from multi-select-mr07-r08).
- **large_meeting (false)** and **training (false)** mean devices **d**, **e**, and **f** are not required (from device-configuration-based-on-booking-attributes).

## Execution Checklist
1. **Check device x**: If on, turn it off (required by breakout_groups being false).
2. **Check device b**: If off, turn it on (required by remote_attendees being true).
3. **Verify final state**: Ensure only devices **a** and **b** are on, and all others (x, f, d, e) are off.
4. Call `ready()` once all conditions are met.

## Cautions
- Only adjust devices explicitly tied to active attributes (remote_attendees, breakout_groups).
- Avoid over-configuring devices not required by the policy.
- If all switches start correct, call `ready()` immediately.
- The policy limits devices to requirements from up to two attributes; avoid forcing devices not explicitly tied to booking parameters.

Current observations and environment feedback always override this skill.