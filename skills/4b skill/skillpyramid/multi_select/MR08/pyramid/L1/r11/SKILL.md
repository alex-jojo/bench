---
name: multi-select-mr08-r11
description: |
  Select devices for a meeting based on attributes using a reusable mapping framework.
---

# Device Selection for Meeting Attributes

## Purpose  
This skill delegates device selection to a reusable framework that maps meeting attributes to required devices.

## When to Use  
- When device selection depends on meeting attributes (presentation, remote_attendees, etc.).  
- When a skill needs to leverage a standardized attribute-to-device mapping logic.

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are provided | provides: device selection logic]  
2. Validate the on-list matches exactly the devices required by the attributes.  
3. Call `ready()` only when the on-list contains no extras or untested additions.  

## Verification  
- Confirm the on-list matches exactly the devices enabled by the attribute-to-device-mapping skill.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
