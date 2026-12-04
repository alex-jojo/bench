# Meeting Room Configuration for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to the setup policy when remote attendees are expected, ensuring only required devices are active.

## Possible Strategies
1. Check if `remote_attendees` is true in the booking attributes
2. Apply device configuration rules for remote scenarios
3. Verify all non-required devices are powered off
4. Confirm setup with `ready()` call

## Retrieved Lessons
- From `breakout-groups-configuration`: Device configuration patterns for remote attendees show that device y should be enabled when remote_attendees is true
- From `multi-select-mr09-r14`: When remote_attendees is true, device y must be on to support remote connections
- From `multi-select-mr09-r17`: Provisional room setup logic for remote scenarios requires ensuring only necessary devices are active

## Execution Checklist
1. Confirm current device states from the on-list
2. If `remote_attendees` is true:
   - Ensure device y is on (set if not already on)
   - Ensure any non-required devices (like x) are off
3. Verify all required devices are on and others are off
4. Call `ready()` when configuration is complete

## Cautions
- Device catalog rules may require additional attributes beyond remote_attendees; verify policy dependencies before finalizing setup
- Do not assume device requirements without explicit policy guidance
- Always check the current on-list before making changes to avoid redundant operations

Current observations and environment feedback always override this skill.