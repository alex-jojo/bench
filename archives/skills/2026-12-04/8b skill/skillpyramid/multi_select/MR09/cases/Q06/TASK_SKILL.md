# Room Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for breakout groups and remote attendees by managing device states according to the booking attributes and confirm readiness.

## Possible Strategies
1. Ensure device x is off when breakout_groups is true (per device-x-off-breakout-groups).
2. Verify other devices based on attributes, prioritizing confirmed rules from retrieved skills.
3. Call ready() once all required devices are in the correct state.

## Retrieved Lessons
- **Device x must be off** when `breakout_groups` is true (from `device-x-off-breakout-groups`).
- **Remote attendees require device x to be on** unless `breakout_groups` is true (from `multi-select-mr09-r10`).

## Execution Checklist
1. **Check breakout_groups status**: Confirm `breakout_groups` is true (it is).  
2. **Adjust device x**:  
   - If x is on (current state), call `set_device("x", false)`.  
   - Verify x is off in the updated on-list.  
3. **Validate other devices**:  
   - No additional rules apply for this configuration (no evidence for other devices).  
4. **Confirm readiness**: Call `ready()` once all adjustments are complete.  

## Cautions
- This skill assumes device x is the only adjustable device for this configuration.  
- If other devices (e.g., `a`, `b`, `d`) require adjustment, additional rules may be needed.  
- Always verify the final on-list matches the target state before calling `ready()`.  

Current observations and environment feedback always override this skill.