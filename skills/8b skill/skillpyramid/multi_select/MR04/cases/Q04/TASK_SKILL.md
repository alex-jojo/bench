# Room Setup for Presentation, Breakout Groups, and Remote Attendees  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Configure devices for a meeting with breakout groups, a presentation, and remote attendees by applying attribute-based rules and adjusting initial device states.  

## Possible Strategies  
1. **Activate required devices** based on `breakout_groups`, `presentation`, and `remote_attendees` attributes.  
2. **Deactivate non-required devices** not covered by these attributes.  
3. **Verify device states** against the target configuration derived from booking attributes.  
4. **Call `ready()`** when all devices match the target state.  

## Retrieved Lessons  
- **Always-on devices**: `a` and `d` are always on for breakout groups (from `room-setup-training-breakout-groups`).  
- **Presentation adjustments**: `b` and `e` may need activation for presentations (from `multi-select-mr04-r16`).  
- **Remote attendees**: `b` and `e` are explicitly turned on for remote attendees (from `room-setup-large-meeting-remote`).  
- **Exclude untested devices**: `c` and `y` are not required unless explicitly tested (from `room-setup-training-breakout-groups`).  

## Execution Checklist  
1. **Check initial state**: Devices `a`, `b`, `d`, `e` are on.  
2. **Adjust device `e`**: Turn off `e` if it was initially on (observed in `room-setup-training-breakout-groups`).  
3. **Activate device `b`**: Ensure `b` is on for remote attendees and presentations.  
4. **Confirm `a` and `d`**: Leave `a` and `d` on as they are always required for breakout groups.  
5. **Deactivate `c` and `y`**: Ensure they are off unless explicitly required by attributes.  
6. **Call `ready()`**: Finalize when all devices match the target state.  

## Cautions  
- **Assume device catalog accuracy**: If `c` or `y` are required, adjust based on new evidence.  
- **Avoid untested rules**: Do not modify devices not covered by the attributes (e.g., `c`).  
- **Prioritize explicit rules**: Override default states if attributes explicitly require changes.  

Current observations and environment feedback always override this skill.