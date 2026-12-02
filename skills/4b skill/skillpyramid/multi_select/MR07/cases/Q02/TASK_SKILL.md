# Room Setup Based on Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a presentation-based booking by ensuring devices are on/off according to the booking attributes and policy.

## Possible Strategies
1. Identify devices required for presentation (true) and other attributes.
2. Verify current device states against the policy.
3. Adjust devices to match the target state.
4. Confirm room is ready by calling `ready()`.

## Retrieved Lessons
- **Presentation (true)** requires devices **a**, **b**, **d**, and **e** to be on (as confirmed by the initial on-list and policy rules).
- **Remote_attendees (false)**, **training (false)**, and **breakout_groups (false)** do not require additional devices.
- **Large_meeting (false)** and **breakout_groups (false)** confirm device **f** is off (consistent with the initial on-list).

## Execution Checklist
1. **Check current device states**: Devices **a**, **b**, **d**, **e** are on; **f** is off (matches policy).
2. **Verify against booking attributes**: Presentation is true, requiring devices **a**, **b**, **d**, **e** to be on.
3. **Confirm no other devices are required**: Since **remote_attendees**, **training**, **large_meeting**, and **breakout_groups** are false, no additional devices are needed.
4. **Call `ready()`**: The initial state already matches the target state (all required devices are on, others are off).

## Cautions
- Ensure device catalog aligns with booking attributes.
- Verify device states before adjustments.
- If the initial state does not match the target, adjust devices one at a time and confirm each change.