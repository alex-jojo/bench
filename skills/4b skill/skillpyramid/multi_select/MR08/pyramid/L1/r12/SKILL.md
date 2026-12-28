---
name: multi-select-mr08-r12
description: |
  Selects devices based on meeting attributes using a reusable mapping framework.
---

# Multi-Select MR08-R12

## Purpose  
This skill delegates device selection logic to a reusable attribute-to-device mapping framework, ensuring consistency across different meeting scenarios.

## When to Use  
- When selecting devices based on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).  
- When requiring a standardized method for device enablement/ disablement based on factual conditions.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: presentation, remote_attendees, training, large_meeting, breakout_groups | provides: device selection based on attributes]  
2. **Exclusion logic**: Disable devices not tied to attributes (e.g., door occupancy sign (b), background music (x), decorative lights (y)).  
3. **Validation**: Ensure the final on-list contains only devices directly required by the attributes.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
