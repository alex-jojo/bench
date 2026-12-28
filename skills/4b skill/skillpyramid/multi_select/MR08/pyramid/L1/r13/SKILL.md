---
name: multi-select-mr08-r13
description: |
  Determines required devices for a meeting based on attributes using a reusable mapping framework.
---

# Multi-Select MR08-R13

## Purpose  
This skill identifies required devices for a meeting by delegating attribute-to-device mapping logic to a reusable framework.

## When to Use  
- When selecting devices based on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).  
- When the device selection logic is abstracted into a separate skill.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device mapping logic]  
2. Validate the final on-list matches exactly the devices required by the attributes.  
3. Exclude any untested devices (e.g., door occupancy sign (b), background music (x), decorative lights (y)) unless explicitly justified by policy.  

## Verification  
- Confirm the on-list contains only devices directly required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless policy-specific.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
