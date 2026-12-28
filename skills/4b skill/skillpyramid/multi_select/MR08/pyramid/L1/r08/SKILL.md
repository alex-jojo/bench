---
name: multi-select-mr08-r08
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that when a meeting includes a **presentation** (true), **remote attendees** (true), and a **small group** (large_meeting: false), the required devices are **projector (c)**, **video conferencing terminal (d)**, **main lighting (a)**, and **door occupancy sign (b)**. These devices are enabled in the successful final on-list, confirming their necessity.  

**Supported Rules:**  
1. **Presentation (true)** → **Projector (c)** is required.  
2. **Remote attendees (true)** → **Video conferencing terminal (d)** is required.  
3. **Main lighting (a)** and **door occupancy sign (b)** are always required, regardless of attributes.  

**Unresolved Alternatives:**  
- **Shared whiteboard link (f)** or **background music (x)** are not explicitly required by the evidence, though they might be contextually plausible.  
- **Decorative lights (y)** are not included, as the policy prioritizes functional devices over aesthetics.  

**Evidence-Based Exclusions:**  
- **Training (false)** does not negate the need for the projector (c) due to the presentation.  
- **Breakout groups (false)** means no additional devices are required beyond the four listed.  

**Applicability:**  
This skill applies to meetings with a presentation, remote attendees, and small groups, where functional lighting and remote connectivity are prioritized.

## Purpose  
This skill delegates device selection logic to a generalized attribute-to-device mapping framework, ensuring alignment with policy and factual conditions.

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
1. [reuse skill: attribute-to-device-mapping | when: attributes are evaluated | provides: device selection based on factual conditions]  
2. Enable **main lighting (a)** and **door occupancy sign (b)** as always required, regardless of attributes.  
3. Validate the final on-list to ensure only devices directly required by attributes are enabled.  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
