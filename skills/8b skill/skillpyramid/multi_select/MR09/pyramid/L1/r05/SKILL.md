---
name: multi-select-mr09-r05
description: |
  Skill: Device Selection for Training with Remote Attendees using Large Meeting Foundational Devices
---

### Skill: Device Selection for Training with Remote Attendees

**Supported Rules:**  
For a training session (`training = true`) with remote attendees (`remote_attendees = true`), the required devices are:  
- **Main lighting (a)** and **Door occupancy sign (b)**: Reused from the large-meeting-foundational-devices skill for large groups.  
- **Video conferencing terminal (d)**: Mandatory for remote participants.  
- **Lectern amplification (e)**: Required for audio during training.  

**Excluded Devices:**  
- **Projector (c)**: Not required here, as no presentation was planned (`presentation = false`).  
- **Decorative lights (y)**: Unnecessary; the task failed due to its inclusion.  

**Unresolved Alternatives:**  
- **Shared whiteboard link (f)**: Not mentioned in the initial request, so its necessity remains untested.  
- **Background music (x)**: Not referenced in the conditions, so its relevance is unresolved.  

**Evidence:**  
- The trajectory enabled `c` and `y` without reward, while `a`, `b`, `d`, and `e` were rewarded.  
- The final `ready()` call failed due to extra devices (`c`, `y`), confirming their exclusion.  
- The policy’s fixed setup rules align with the observed rewards and failure.  

**Applicability:**  
This rule applies only to training sessions with remote attendees and no presentation. Other scenarios (e.g., large meetings, breakout groups) may require different configurations.

## Workflow
1. [reuse skill: large-meeting-foundational-devices | when: large_meeting = true | provides: main lighting and door occupancy sign]  
2. Enable **Video conferencing terminal (d)** for remote participants.  
3. Enable **Lectern amplification (e)** for audio during training.  

## Verification
- Confirm `d` and `e` are enabled in the on-list.  
- Ensure no unnecessary devices are included (validated by reward system in historical records).  

## Constraints / Guardrails
- Only applies when `training = true` and `remote_attendees = true`.  
- Relies on `large-meeting-foundational-devices` for foundational lighting and occupancy sign.  
- Does not override or conflict with other attribute-specific rules (e.g., `presentation = true` may require additional devices).  

## Output
- `d` (Video conferencing terminal) and `e` (Lectern amplification) enabled for training with remote attendees.
