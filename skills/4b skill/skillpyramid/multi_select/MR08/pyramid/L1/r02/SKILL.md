---
name: multi-select-mr08-r02
description: |
  Delegates device selection logic to a reusable framework that maps meeting attributes to required devices, ensuring compliance with policy and attribute-based requirements.
---

# Multi-Select MR08-R02

## Purpose  
This skill delegates device selection logic to a reusable framework that maps meeting attributes to required devices, ensuring compliance with policy and attribute-based requirements.

## When to Use  
- When device selection depends on explicit meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).  
- When a skill needs to delegate attribute-to-device mapping logic to a generalized framework.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
[reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device selection based on attributes]  
1. **Validation**: Ensure the final on-list contains only devices directly required by the attributes.  
   - Exclude devices not tied to attributes (e.g., door occupancy sign (b), background music (x), decorative lights (y)).  
   - Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
