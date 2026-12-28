---
name: multi-select-mr08-r03
description: |
  Selects required devices for a booking based on meeting attributes using a reusable mapping framework.
---

# Device Selection for Meeting Attributes

## Purpose  
This skill delegates device selection logic to a reusable framework that maps meeting attributes to required devices.

## When to Use  
- When selecting devices based on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).  
- When the device selection logic is governed by explicit factual conditions.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. [reuse skill: attribute-to-device-mapping | when: presentation, remote_attendees, training, large_meeting, breakout_groups | provides: device selection based on attributes]  
2. Validate the output devices match the required on-list.  
3. Ensure no untested devices (e.g., door occupancy sign (b)) are included.  

## Verification  
- Confirm the on-list contains exactly the devices required by the attributes.  
- Reject any untested additions unless explicitly justified by policy.  

## Constraints / Guardrails  
- Relies on the shared skill's logic for attribute-to-device mapping.  
- Excludes devices not tied to attributes (e.g., door occupancy sign (b), background music (x), decorative lights (y)).  
- Adheres to fixed setup policies (e.g., always-on lighting) only if explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
