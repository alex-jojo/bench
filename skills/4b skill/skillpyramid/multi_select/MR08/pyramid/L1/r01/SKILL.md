---
name: multi-select-mr08-r01
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that for a training session with remote attendees and a large group, the required devices are **Video conferencing terminal (d)**, **Main lighting (a)**, **Door occupancy sign (b)**, and **Lectern amplification (e)**.  

# Multi-Select MR08-R01

## Purpose  
This skill delegates device selection to a reusable framework that maps meeting attributes to required devices, ensuring alignment with policy and factual conditions.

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
1. [reuse skill: attribute-to-device-mapping | when: training is true, remote_attendees is true, large_meeting is true | provides: device selection based on attributes]  
2. Validate the on-list matches exactly the devices required by the attributes.  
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
