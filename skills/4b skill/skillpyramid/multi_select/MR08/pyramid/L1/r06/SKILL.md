---
name: multi-select-mr08-r06
description: |
  **Provisional Skill:** Selects devices based on meeting attributes using a reusable mapping framework.
---

# Multi-Select MR08-R06

## Purpose  
This skill selects required devices for a booking by delegating attribute-to-device mapping logic to a reusable framework.

## When to Use  
- When device selection depends on explicit meeting attributes.  
- When a skill needs to leverage a standardized mapping framework for device requirements.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: mapping of attributes to required devices]  
2. Validate the on-list against the mapping output.  
3. Disable untested devices (e.g., door occupancy sign (b)) unless explicitly justified.  
4. Ensure the final on-list contains only devices directly required by the attributes.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
