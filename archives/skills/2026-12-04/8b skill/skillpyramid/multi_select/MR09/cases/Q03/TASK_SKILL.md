# Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes (breakout groups and presentation) by ensuring required devices are on and others are off, following the venue's fixed setup policy.

## Possible Strategies
1. **Enforce device-x-off-breakout-groups**: Ensure device x is off when breakout_groups is true.
2. **Activate always-required devices**: Ensure devices 'b', 'd', and 'f' are on regardless of attributes.
3. **Adjust presentation-specific devices**: Turn on device 'a' when presentation is true.
4. **Deactivate non-required devices**: Turn off device 'e' if it is on but not required.

## Retrieved Lessons
- **device-x-off-breakout-groups**: Device x must be off when breakout_groups is true.
- **multi-select-mr09-r20**: Devices 'b', 'd', and 'f' are always required (on). Device 'a' is required when presentation is true.
- **multi-select-mr09-r05**: Device 'e' is not explicitly required under the current attributes (breakout_groups=true, presentation=true, remote_attendees=false), so it should be off.

## Execution Checklist
1. **Check device x**:  
   - If device x is on, set it to off using `set_device("x", false)`.  
   - *Rationale*: Breakout groups require device x to be off.  

2. **Ensure always-required devices are on**:  
   - If device 'f' is off, set it to on using `set_device("f", true)`.  
   - *Rationale*: Devices 'b', 'd', and 'f' are always required.  

3. **Adjust presentation-specific devices**:  
   - If device 'a' is off, set it to on using `set_device("a", true)`.  
   - *Rationale*: Presentation requires device 'a' to be on.  

4. **Deactivate non-required devices**:  
   - If device 'e' is on, set it to off using `set_device("e", false)`.  
   - *Rationale*: Device 'e' is not required under the current attributes.  

5. **Confirm readiness**:  
   - Call `ready()` only after all required devices are on and others are off.  

## Cautions
- **Assume device catalog IDs match expected naming**: If device IDs differ, the skill may fail.  
- **Initial observation overrides defaults**: The skill assumes the initial state matches the booking profile, but explicit checks are required.  
- **Avoid overwriting required states**: Do not turn off devices 'b', 'd', or 'f' unless explicitly instructed.  
- **Handle device x carefully**: If device x is already off, no action is needed, but confirm it remains off.  

Current observations and environment feedback always override this skill.