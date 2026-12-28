---
name: multi-select-mr08-r05
description: |
  **Provisional Skill: Required Devices for Training with Presentation and Breakout Groups**
---

# Provisional Skill: Required Devices for Training with Presentation and Breakout Groups

## Purpose  
This skill delegates device selection logic to a generalized attribute-to-device mapping framework, ensuring compliance with the fixed setup policy and factual conditions.

## When to Use  
- When attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) directly influence device requirements.  
- When a skill needs to delegate device selection logic based on factual conditions.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device requirements based on attributes]  
2. Validate the on-list to ensure it contains only devices directly required by the attributes.  
3. Exclude untested devices (e.g., door occupancy sign (b), background music (x), decorative lights (y)) unless policy-specific.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
