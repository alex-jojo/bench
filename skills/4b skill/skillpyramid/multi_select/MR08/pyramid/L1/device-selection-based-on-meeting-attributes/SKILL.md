---
name: device-selection-based-on-meeting-attributes
description: |
  A high-level skill that delegates device selection logic to a reusable attribute-to-device mapping framework.
---

# Device Selection Based on Meeting Attributes  

## Purpose  
This skill abstracts the process of selecting devices based on meeting attributes by delegating to a reusable attribute-to-device mapping framework.

## When to Use  
- When booking a meeting, training, or event requiring device selection.  
- When attributes (e.g., remote attendees, breakout groups) influence device requirements.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
[reuse skill: attribute-to-device-mapping | when: attributes are provided | provides: device selection based on attributes]  

## Verification  
- Confirm the final on-list contains exactly the devices required by the attributes.  
- Ensure no untested devices (e.g., door occupancy sign) are included unless explicitly justified.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
