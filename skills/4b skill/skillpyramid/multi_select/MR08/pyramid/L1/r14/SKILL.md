---
name: multi-select-mr08-r14
description: |
  **Skill Output:**
---

The trajectory confirms that the required devices for the training session are **a (Main lighting)**, **b (Door occupancy sign)**, **d (Video conferencing terminal)**, **e (Lectern amplification)**, and **f (Shared whiteboard link)**. These devices align with the conditions:  
- **Remote attendees (true)** necessitate **d** (video conferencing) and **b** (occupancy sign).  
- **Breakout groups (true)** require **f** (whiteboard link) for collaboration.  
- **Training (true)** implies **e** (amplification) for audio support, even without a presentation.  
- **Small group (false)** and **no presentation (false)** exclude devices like **c (Projector)**, which are not enabled.  

**Unresolved alternatives:**  
- **Device c (Projector)** is untested: the policy may require it for training, but the trajectory’s success suggests it is not needed here.  
- **Device x (Background music)** is not enabled, but its necessity is not ruled out by the evidence.  

**Rules supported by evidence:**  
- Remote attendees → **d** (video conferencing terminal).  
- Breakout groups → **f** (shared whiteboard link).  
- Training → **e** (lectern amplification).  
- Lighting (a) is always required, as no evidence excludes it.  

**Unconfirmed possibilities:**  
- The absence of **c (Projector)** may reflect a policy that prioritizes whiteboard links over projectors for training.  
- **Device x (Background music)** could be required for a small group, but its absence is not ruled out.  

**Final on-list:** `["a", "b", "d", "e", "f"]` (confirmed via `ready()`).

# Attribute-to-Device Selection for Training Sessions  

## Purpose  
This skill delegates device selection to a reusable framework that maps meeting attributes to required devices based on explicit factual conditions.  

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
[reuse skill: attribute-to-device-mapping | when: attributes evaluated | provides: attribute-to-device mapping]  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
