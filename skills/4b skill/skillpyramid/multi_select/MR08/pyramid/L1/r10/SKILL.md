---
name: multi-select-mr08-r10
description: |
  Select devices for a large meeting with presentation using attribute-based mapping.
---

# Device Selection for Large Meeting with Presentation

## Purpose  
This skill delegates device selection to a standardized attribute-to-device mapping framework, ensuring consistency with organizational policies.

## When to Use  
- When selecting devices for a large meeting with presentation requirements.  
- When attribute-based device mapping is needed instead of manual selection.

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device mapping based on attributes]  
2. Validate the on-list against the five attributes to ensure no untested additions (e.g., door occupancy sign (b)).  
3. Confirm the final on-list contains only devices directly required by the attributes.  

## Verification  
- Check that the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
