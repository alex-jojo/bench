---
name: multi-select-mr08-r09
description: |
  Select devices based on meeting attributes using a reusable mapping framework.
---

# Multi-Select MR08-R09

## Purpose  
This skill delegates device selection to a reusable attribute-to-device mapping framework, ensuring alignment with policy and factual conditions.

## When to Use  
- When device selection depends on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).  
- When a skill needs to apply standardized device logic based on factual conditions.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device selection based on attributes]  
2. Validate the on-list against policy:  
   - Exclude untested devices (e.g., door occupancy sign (b), background music (x), decorative lights (y)).  
   - Ensure no devices are enabled without explicit attribute linkage.  
3. Confirm the on-list matches exactly the devices required by the attributes.  

## Verification  
- Check that the on-list contains only devices directly required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
