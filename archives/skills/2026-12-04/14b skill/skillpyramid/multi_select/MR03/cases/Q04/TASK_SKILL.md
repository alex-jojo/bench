# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine device activation/deactivation states by evaluating combinations of booking attributes (breakout_groups, presentation, remote_attendees) against a fixed policy derived from historical trajectories.

## Possible Strategies
1. **Attribute Combination Analysis:** Evaluate the current booking attributes (breakout_groups = true, presentation = true, remote_attendees = true) against historical rules.
2. **Device State Adjustment:** Use set_device() to toggle devices based on attribute-specific rules (e.g., turning off non-required devices, ensuring required devices are on).
3. **Verification:** Confirm all required devices are on and others are off before calling ready().

## Retrieved Lessons
- **device-configuration-booking-attributes:** Devices are controlled by up to two attributes at a time (e.g., breakout_groups + presentation).
- **multi-select-mr03-r09:** When presentation is true, devices a, b, c, e may be required (but large_meeting is false here).
- **multi-select-mr03-r11:** Remote_attendees may require devices a, b, c, d (but training is false here).
- **multi-select-mr03-r03:** Breakout_groups may require devices a, b, d and turn off y.
- **multi-select-mr03-r13:** Presentation + breakout_groups may require devices a, b, c, d, f (but training is false here).

## Execution Checklist
1. **Evaluate Attributes:** Confirm current booking attributes: breakout_groups = true, presentation = true, remote_attendees = true.
2. **Apply Rules:**
   - **Breakout Groups:** Ensure devices a, b, d are on (from multi-select-mr03-r03). If y is on, turn it off.
   - **Presentation:** Based on multi-select-mr03-r09, ensure devices a, b, c, e are on (but large_meeting is false, so this may not apply directly).
   - **Remote Attendees:** From multi-select-mr03-r11, ensure devices a, b, c, d are on (but training is false, so this may not apply directly).
3. **Adjust Devices:**
   - If device c is off, turn it on (based on presentation or remote_attendees rules).
   - If device y is on, turn it off (based on breakout_groups rule).
4. **Confirm Readiness:** Call ready() only when all required devices (a, b, c, d, e) are on and non-required devices (y, f, etc.) are off.

## Cautions
- **Partial Rules:** Some rules (e.g., presentation + large_meeting) do not apply directly since large_meeting is false.
- **Ambiguity:** The exact required devices for presentation + breakout_groups are not fully confirmed; use the most relevant rules.
- **Iterative Checks:** Adjust devices one at a time and verify the updated on-list after each change.
- **Policy Consistency:** Ensure all device states align with the fixed policy, even if initial states seem correct.

Current observations and environment feedback always override this skill.