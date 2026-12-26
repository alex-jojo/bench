# Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups and presentation requirements by ensuring required devices are on and others are off according to the policy.

## Possible Strategies
1. Ensure devices a and b are on for breakout groups
2. Verify presentation requirements (device e)
3. Turn off non-essential devices like d
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- **enable-devices-a-b-for-breakout-groups**: Guarantees devices a and b are on when breakout_groups is true
- **multi-select-mr07-r16**: Handles presentation requirements with breakout groups
- **multi-select-mr07-r17**: Provides guidance on device d for large meetings

## Execution Checklist
- [ ] Verify breakout_groups is true (already confirmed)
- [ ] Confirm devices a and b are on (already on)
- [ ] Check if device d should be on: 
  - Since large_meeting is false, device d should be off
- [ ] Ensure device e (presentation) is on (already on)
- [ ] Turn off device d if it's currently on
- [ ] Call ready() when all required devices are on and others are off

## Cautions
- Device d may require special handling if large_meeting is true (not applicable here)
- Presentation requirements might involve additional devices not covered by this skill
- Always verify the final on-list matches the policy requirements before calling ready()

Current observations and environment feedback always override this skill.