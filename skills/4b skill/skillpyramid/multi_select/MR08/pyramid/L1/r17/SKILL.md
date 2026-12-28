---
name: multi-select-mr08-r17
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**  
- **Training (true)** requires **Projector (c)** and **Shared whiteboard link (f)** for presentation and interactive content.  
- **Presentation (true)** necessitates **Lectern amplification (e)** for audio support.  
- **In-person (remote_attendees false)** excludes **Video conferencing terminal (d)**.  
- **Small group (large_meeting false)** and **No breakout groups (breakout_groups false)** rule out additional infrastructure.  

**Evidence for Inclusion:**  
- **c (Projector)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)** are explicitly enabled in the trajectory and align with training and presentation requirements.  

**Evidence for Exclusion:**  
- **a (Main lighting)**, **b (Door occupancy sign)**, **d (Video conferencing terminal)**, and **y (Decorative lights)** are not required by the attributes (e.g., no need for lighting in a small in-person training, no video conferencing for in-person attendees).  

**Unresolved Alternatives:**  
- **Door occupancy sign (b)**: Not explicitly required by the attributes, but its inclusion in the trajectory suggests it may be context-dependent (e.g., venue policy).  
- **Decorative lights (y)**: Not tied to any attribute, so its presence could depend on venue aesthetics rather than functional needs.  

**Final Determination:**  
The required devices for this booking are **c (Projector)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)**. The trajectory’s inclusion of extra devices (a, b, d, y) led to a failed task, as they are not mandated by the attributes.

# Attribute-to-Device Mapping Integration

## Purpose  
This skill provides a generalized method to determine which devices are required, untested, or excluded based on the five meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). It delegates device selection logic to the `attribute-to-device-mapping` skill.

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
1. [reuse skill: attribute-to-device-mapping | when: presentation, remote_attendees, training, large_meeting, breakout_groups | provides: device selection based on attributes]  
2. Validate the on-list matches exactly the devices required by the attributes.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
