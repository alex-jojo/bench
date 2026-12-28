---
name: multi-select-mr01-r16
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory indicates that devices `b` (Door occupancy sign) and `e` (Lectern amplification) were enabled, but the task failed. Based on the request attributes (large_meeting: true, remote_attendees: true, training: true), the required devices are **projector (c)** and **video conferencing terminal (d)**.  

- **Evidence rules out**:  
  - `b` (Door occupancy sign) is untested as it is not required for a training session with remote attendees.  
  - `e` (Lectern amplification) is untested; while it may support voice, the evidence does not confirm its necessity.  

- **Unresolved alternative**:  
  - `e` (Lectern amplification) could be required for voice amplification in a training session, but the trajectory’s success depends on including `c` (projector) and excluding `b` and `e`.  

**Applicability**:  
- `d` (Video conferencing terminal) is required for remote_attendees.  
- `c` (Projector) is required for training sessions.  
- `b` and `e` are untested and may not be needed.  

**Resolution**:  
The correct on-list must include `c` and `d`, but the trajectory included `b` and `e`, leading to failure. Future steps should prioritize enabling `c` and `d`, while avoiding `b` and `e` unless confirmed by policy.

# Multi-Select MR01-R16

## Purpose
A specific instance of device selection for a training session with remote attendees, using attribute-based rules and venue policies.

## When to Use
- When selecting devices for a training session with remote attendees and a large meeting
- When venue policies dictate default configurations for large meetings
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training: true, remote_attendees: true, large_meeting: true)
- Venue-fixed device policies (e.g., always-on devices for large meetings)
- Attribute-specific device rules (e.g., projector for training, video conferencing for remote attendees)

## Workflow
[reuse skill: device-selection-logic | when: evaluating attributes | provides: device selection based on booking attributes and venue policies]
1. Enable projector (c) for training session
2. Enable video conferencing terminal (d) for remote attendees
3. Disable door occupancy sign (b) and lectern amplification (e) as they are not required by attributes or policies
4. Confirm final on-list contains only projector (c) and video conferencing terminal (d)

## Verification
- Confirm all required devices (c, d) are enabled
- Ensure no unnecessary devices (b, e) are included
- Verify alignment with venue-fixed policies for large meetings
- Check that attribute-specific rules are correctly applied

## Constraints / Guardrails
- Do not assume devices are required unless proven by attributes or policies
- Avoid including devices not explicitly required by attributes
- Respect venue-fixed policies for always-on devices
- Resolve conflicts by prioritizing attribute rules over fixed policies when applicable

## Output
A validated list of required devices that:
- Matches attribute-specific rules (projector for training, video conferencing for remote attendees)
- Aligns with venue-fixed policies for large meetings
- Contains no unnecessary devices
- Reflects the correct balance between attribute requirements and policy defaults
