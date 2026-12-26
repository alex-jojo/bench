---
name: enable-device-when-attribute
description: |
  Enable specific devices based on predefined attribute conditions.
---

# Enable Device Based on Attribute Conditions  

## Purpose  
Delegate device enablement for d (video conferencing terminal), c (projector), b (door occupancy sign), and f (shared whiteboard link) to a shared atomic skill based on their corresponding attributes.  

## When to Use  
When a meeting or training session has the following attributes:  
- `remote_attendees` = true → enable d  
- `presentation` = true → enable c  
- `large_meeting` = true → enable b  
- `breakout_groups` = true → enable f  

## Inputs / Expected Context  
- Task attributes: `remote_attendees`, `presentation`, `large_meeting`, `breakout_groups`  
- No other context (e.g., training, small group) is considered for device enablement.  

## Workflow  
1. [reuse skill: enable-device-when-attribute-shared | when: attribute conditions met | provides: device enablement logic for d, c, b, f]  
2. Confirm that enabled devices match the attributes:  
   - d is enabled ⇔ `remote_attendees` is true.  
   - c is enabled ⇔ `presentation` is true.  
   - b is enabled ⇔ `large_meeting` is true.  
   - f is enabled ⇔ `breakout_groups` is true.  

## Verification  
- Confirm that enabled devices match the attributes:  
  - d is enabled ⇔ `remote_attendees` is true.  
  - c is enabled ⇔ `presentation` is true.  
  - b is enabled ⇔ `large_meeting` is true.  
  - f is enabled ⇔ `breakout_groups` is true.  

## Constraints / Guardrails  
- This skill does not consider other attributes (e.g., `training`, `main lighting`) for device enablement.  
- Device enablement is strictly tied to the four listed attributes.  

## Output  
A list of enabled devices corresponding to the active attributes (`d`, `c`, `b`, or `f`).
