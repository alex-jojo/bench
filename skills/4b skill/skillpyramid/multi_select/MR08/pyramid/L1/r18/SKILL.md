---
name: multi-select-mr08-r18
description: |
  **Provisional Skill:**
---

This skill delegates device selection to a generalized attribute-to-device mapping framework, ensuring compliance with the venue's fixed setup policies and factual requirements.

# Device Selection Based on Meeting Attributes

## Purpose  
This skill uses a reusable framework to map meeting attributes to required devices, ensuring alignment with venue policies and factual conditions.

## When to Use  
- When device selection depends on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).  
- When a skill needs to delegate device selection logic based on factual conditions.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: attribute-to-device mapping logic]  
2. Validate the on-list against the five attributes, ensuring only directly required devices are enabled.  
3. Exclude untested devices (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
