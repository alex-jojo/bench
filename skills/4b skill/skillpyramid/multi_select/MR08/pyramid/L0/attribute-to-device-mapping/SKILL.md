---
name: attribute-to-device-mapping
description: |
  A reusable framework for mapping meeting attributes to required devices based on explicit factual conditions.
---

# Attribute-to-Device Mapping  

## Purpose  
This skill provides a generalized method to determine which devices are required, untested, or excluded based on the five meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).  

## When to Use  
- When attributes directly influence device requirements.  
- When a skill needs to delegate device selection logic based on factual conditions.  

## Inputs / Expected Context  
- **presentation**: Boolean (true/false).  
- **remote_attendees**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
1. **Attribute evaluation**:  
   [reuse skill: attribute-to-device-mapping | when: attribute evaluation | provides: device mapping]  
   - **presentation (true)** → Enable **projector (c)**, **lectern amplification (e)**.  
   - **remote_attendees (true)** → Enable **video conferencing terminal (d)**.  
   - **training (true)** → Enable **shared whiteboard link (f)** if breakout_groups is true.  
   - **large_meeting (true)** → Enable **main lighting (a)**.  
   - **breakout_groups (true)** → Enable **shared whiteboard link (f)**.  
2. **Exclusion logic**:  
   - Disable devices not tied to attributes (e.g., door occupancy sign (b), background music (x), decorative lights (y)).  
   - Exclude devices if attributes explicitly negate them (e.g., projector (c) if presentation is false).  
3. **Validation**: Ensure the final on-list contains only devices directly required by the attributes.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
