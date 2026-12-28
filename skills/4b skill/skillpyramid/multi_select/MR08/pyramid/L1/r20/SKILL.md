---
name: multi-select-mr08-r20
description: |
  **Skill Output**
---

The trajectory establishes that for a **training session** with **breakout groups** (no presentation, all in-person), the required devices are **Main lighting (a)**, **Door occupancy sign (b)**, **Video conferencing terminal (d)**, **Lectern amplification (e)**, and **Shared whiteboard link (f)**.  

- **Confirmed rules**:  
  - **Training (true)** necessitates **Lectern amplification (e)** and **Shared whiteboard link (f)** for instructional support.  
  - **Breakout groups (true)** requires **Video conferencing terminal (d)** for group coordination.  
  - **No presentation (false)** rules out **Projector (c)**.  
  - **Large meeting (false)** and **remote_attendees (false)** mean **Door occupancy sign (b)** and **Main lighting (a)** are standard for in-person settings.  

- **Unresolved alternatives**:  
  - **Door occupancy sign (b)** may be required for training sessions, but its necessity is untested in this case (policy could vary).  
  - **Main lighting (a)** is always on for meetings, but its inclusion here is not strictly tied to attributes (e.g., breakout groups or training).  

- **Evidence rules out**:  
  - **Projector (c)** is excluded due to no presentation.  
  - **Background music (x)** and **Decorative lights (y)** are unnecessary for this booking.  

**Final on-list**: `["a", "b", "d", "e", "f"]` (task_success: true).  
**Unconfirmed**: Whether **Door occupancy sign (b)** is required beyond in-person settings.

# Attribute-to-Device Mapping Integration

## Purpose  
This skill provides a generalized method to determine which devices are required, untested, or excluded based on the five meeting attributes. It delegates the core attribute-to-device mapping logic to the `attribute-to-device-mapping` skill for consistent and reusable device selection.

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
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device selection based on meeting attributes]  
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
