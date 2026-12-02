# Room Setup for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for breakout groups, presentation, and remote attendees by applying device rules from retrieved skills and ensuring all devices match the target state.

## Possible Strategies
1. Apply breakout group device rules (a/b on, d/x off).
2. Confirm presentation equipment requirements (device e on).
3. Ensure remote attendee connectivity devices are enabled (device d on).
4. Validate all devices match the target state before calling `ready()`.

## Retrieved Lessons
- **Breakout Groups**: Ensure devices a and b are on, and devices d and x are off.
- **Remote Attendees**: Device d must be on.
- **Presentation**: Device e must be on.
- **Conflict Resolution**: If multiple rules apply to the same device, prioritize rules based on attribute specificity (e.g., remote_attendees overrides breakout_groups for device d).

## Execution Checklist
1. **Check breakout_groups**:  
   - If device `d` is on, turn it off.  
   - If device `x` is on, turn it off.  

2. **Check remote_attendees**:  
   - If device `d` is off, turn it on.  

3. **Check presentation**:  
   - If device `e` is off, turn it on.  

4. **Check device `c`**:  
   - If device `c` is on, turn it off (based on remote_attendees and breakout_groups rules).  

5. **Verify final state**:  
   - Ensure devices `a`, `b`, `d`, `e`, and `f` are on.  
   - Ensure devices `c` and `x` are off.  

6. **Call `ready()`** when all required devices are on and others are off.

## Cautions
- **Device Conflicts**: Resolve conflicts by prioritizing rules based on attribute specificity (e.g., remote_attendees overrides breakout_groups for device `d`).  
- **Unlisted Devices**: Ensure no other devices are on unless explicitly required by the policy.  
- **Initial State**: Avoid unnecessary toggling of devices already in the correct state.  
- **Call Limit**: Reserve one call to `ready()` for final confirmation.  

Current observations and environment feedback always override this skill.