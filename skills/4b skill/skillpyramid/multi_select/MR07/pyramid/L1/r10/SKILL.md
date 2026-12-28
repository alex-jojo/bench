---
name: multi-select-mr07-r10
description: |
  **Skill Output**
---

**Skill Output**  
The trajectory establishes that for a training session with remote attendees and a small group, the required devices are **main lighting (a)**, **video conferencing terminal (d)**, and **lectern amplification (e)**.  

**Evidence for inclusion**:  
- **Main lighting (a)**: Always required for any room use (implicit from historical records).  
- **Video conferencing terminal (d)**: Required for remote attendees (remote_attendees = true).  
- **Lectern amplification (e)**: Likely needed for a training session (training = true), though not explicitly tied to the request.  

**Evidence for exclusion**:  
- **Door occupancy sign (b)**: Not required for a training session with remote attendees.  
- **Shared whiteboard link (f)**: Unnecessary without a presentation (presentation = false).  
- **Projector (c)**: Unnecessary without a presentation (presentation = false).  

**Untested possibility**:  
The need for **lectern amplification (e)** in a training session is not definitively ruled out by the evidence, as the request does not explicitly mention audio requirements.  

**Unresolved alternatives**:  
- Whether **main lighting (a)** is always required (policy may vary).  
- Whether **video conferencing terminal (d)** is strictly required for remote attendees (could depend on venue policy).  

**Applicability**:  
The policy aligns with the trajectory’s outcome, as enabling extra devices (b, c, f) caused the task to fail. The correct on-list should include only **a, d, e**.

# Enable Devices Based on Attributes

## Purpose
This skill enables room devices based on the booking attributes and venue policy, ensuring only required devices are active.

## When to Use
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
[reuse skill: enable-devices-based-on-attributes | when: attributes defined | provides: device enabling based on attributes]

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
