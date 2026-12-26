# Training Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices required for training sessions based on the fixed setup policy, ensuring only necessary devices are activated.

## Possible Strategies
Evaluate each device against the booking attributes using the atomic device-enablement-attributes rules, prioritizing training-specific requirements while avoiding assumptions based on device names.

## Retrieved Lessons
- device-enablement-attributes: Provides core logic for attribute-based device enablement (e.g., training enables lectern amplification)
- multi-select-mr06-r18: Demonstrates training session device provisioning patterns
- multi-select-mr06-r17: Shows how training attribute triggers specific device enablement

## Execution Checklist
1. Check if `training` is true (it is)
2. Enable device `e` (Lectern amplification) as required by training attribute
3. Confirm no other attributes (presentation, remote_attendees, large_meeting, breakout_groups) are true
4. Ensure no additional devices are enabled beyond what's required by the attributes
5. Call `ready()` to confirm room readiness

## Cautions
- Do not assume device necessity based solely on name matches (e.g., "amplification" doesn't automatically mean device e)
- Must strictly follow the fixed setup policy which may differ from intuitive expectations
- Requires precise evaluation of attribute combinations for each device
- Only enable device e for this configuration (all other attributes are false)

Current observations and environment feedback always override this skill.