# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine device activation/deactivation states by evaluating combinations of booking attributes (breakout_groups, remote_attendees) against a fixed policy that maps attribute conditions to device states.

## Possible Strategies
1. Evaluate attribute combinations (breakout_groups=true, remote_attendees=true).
2. Apply attribute-specific rules from historical data:
   - When breakout_groups is true, devices a and e should be on (per R19).
   - When breakout_groups is true, devices x and y should be off (per R20).
3. Iteratively adjust device states using set_device() based on attribute-driven conditions.
4. Confirm readiness with ready() only when all required devices are on and others are off.

## Retrieved Lessons
- From **device-configuration-booking-attributes**: Device states are determined by up to two attributes at a time (e.g., breakout_groups + remote_attendees). The policy is fixed and does not allow dynamic overrides.
- From **multi-select-mr03-r20**: When breakout_groups is true, devices x and y should be off. This aligns with the current booking profile.
- From **multi-select-mr03-r19**: When breakout_groups is true, devices a and e should be on. This applies to the current scenario.

## Execution Checklist
1. **Check current device state**: Devices a and x are on (initial observation).
2. **Apply breakout_groups rule**: 
   - Turn on device e (currently off).
   - Turn off device x (currently on).
3. **Verify no conflicting rules**: No other attributes (training, presentation, large_meeting) are active to modify device states.
4. **Call ready()**: Confirm all required devices (a, e) are on and excluded devices (x, y) are off.

## Cautions
- Requires explicit device catalog mapping to interpret device functions.
- Assumes policy rules align with historical trajectories (e.g., R19, R20).
- Must avoid assuming device functions without explicit catalog information.
- If task fails, consider untested devices (e.g., y, f) or additional attributes (e.g., presentation).

Current observations and environment feedback always override this skill.