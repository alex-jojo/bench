---
name: device-configuration-logic
description: |
  Determine required devices based on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
---

# Device Configuration Logic  

## Purpose  
Provide a procedural schema for enabling/disabling devices based on combinations of meeting attributes, without assuming specific rules for individual scenarios.  

## When to Use  
When configuring room devices for a meeting, training, or presentation, where device requirements depend on attributes like remote attendance, group size, or breakout groups.  

## Inputs / Expected Context  
- Meeting attributes: presentation, remote_attendees, training, large_meeting, breakout_groups  
- Device catalog: IDs and names (a–y)  

## Workflow  
1. **Assess meeting attributes** (presentation, remote_attendees, training, large_meeting, breakout_groups).  
2. **Evaluate device requirements** for each attribute combination using predefined rules (e.g., projector for presentation, video conferencing terminal for remote_attendees).  
3. **Enable required devices** one at a time, ensuring no extra devices are included.  
4. **Confirm readiness** only when the on-list matches the exact required devices for the attributes.  

## Verification  
- Ensure all enabled devices align with the policy for the given attribute combination.  
- Confirm `task_success = true` by checking the final on-list against the required set.  

## Constraints / Guardrails  
- Do not assume device requirements without explicit attribute triggers.  
- Avoid enabling devices not required by the current attribute combination.  
- Follow the policy of exact matches (no extra or missing devices).  

## Output  
A complete set of enabled device IDs that satisfy the room configuration for the specified meeting attributes.
