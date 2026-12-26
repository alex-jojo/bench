---
name: meeting-device-configuration-policy
description: |
  Procedural schema for enabling/disabling devices based on meeting attributes through conditional evaluation of device requirements
---

# Meeting Device Configuration Policy

## Purpose  
Define the overarching methodology for configuring room devices based on combinations of meeting attributes, with lower-level skills implementing specific rule sets for different scenarios.

## When to Use  
When configuring room devices for meetings, training sessions, or presentations where device requirements depend on attributes like remote attendance, group size, or breakout groups.

## Inputs / Expected Context  
- Meeting attributes: presentation, remote_attendees, training, large_meeting, breakout_groups  
- Device catalog: IDs and names (a–y)  
- Historical records of successful configurations for reference  

## Workflow  
1. **Assess meeting attributes** (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine the context.  
2. [reuse skill: device-configuration-logic | when: attribute-based device evaluation | provides: procedural schema for conditional device configuration]  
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
A complete set of enabled device IDs that satisfy the room configuration for the specified meeting attributes, with lower-level skills implementing specific rule sets for different scenarios.
