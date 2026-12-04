---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

1. **Always ensure devices 'a' and 'b' are powered on** as foundational requirements for any meeting setup, regardless of other attributes.  
2. **Conditionally control other devices** based on explicit rules:  
   - When *breakout_groups* is true, set device *f* to **on** and device *y* to **off**.  
   - For other devices (c, d, e, x), apply attribute-specific rules derived from observed patterns (e.g., turning off 'f' when training is true, turning on 'd' when breakout_groups is true).  
3. **Explicitly evaluate every device** against the setup policy for the current booking attributes before calling `ready()`. This includes checking devices not in the initial on-list.  
4. **Avoid toggling devices** unless their required state is unambiguously determined by the policy. Do not assume states based on partial observations.  

