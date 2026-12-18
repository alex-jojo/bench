---
name: multi-select-mr11-r05
description: |
  Skill for training sessions with remote attendees and breakout groups requiring specific device configurations
---

**Skill:**  
For a training session with remote attendees and breakout groups (but no presentation), this skill delegates device enablement to the `device-enablement-by-attribute` skill, which activates the required devices based on the meeting's attributes.

**Applicability:**  
- **Training** (true) necessitates collaboration tools like the shared whiteboard (f) and video conferencing (d) for remote participants.  
- **Remote attendees** (true) require the video conferencing terminal (d).  
- **Breakout groups** (true) imply shared collaboration tools (f) and lighting (a) for visibility.  
- **Small group** (large_meeting = false) excludes larger setups like projectors (c).  

**Excluded Possibilities:**  
- **Projector (c)** is not required here, as no presentation is planned.  
- **Lectern amplification (e)** and **decorative lights (y)** are not needed for this configuration.  

**Unresolved Alternatives:**  
- The **door occupancy sign (b)** might be context-dependent (e.g., required for high-traffic venues), but the evidence from R05 supports its inclusion.  
- **Main lighting (a)** is assumed necessary for visibility, but alternative setups (e.g., natural light) could theoretically suffice.  

**Citation:**  
Trajectory R05 enables devices `d`, `a`, `b`, and `f`, achieving a successful outcome. The absence of a presentation (false) and small group size (large_meeting = false) rules out projectors (c) and other large-meeting tools.

# Device Enablement for Training with Remote Attendees and Breakout Groups

## Purpose
Activates devices for training sessions with remote attendees and breakout groups by reusing the `device-enablement-by-attribute` skill.

## When to Use
- When configuring rooms for training sessions with remote participants and breakout groups.  
- For scenarios requiring precise device activation based on meeting attributes.

## Inputs / Expected Context
- Boolean attributes: `training = true`, `remote_attendees = true`, `breakout_groups = true`, `large_meeting = false`.  

## Workflow
1. **Reuse device-enablement-by-attribute**:  
   ```text
   [reuse skill: device-enablement-by-attribute | when: training=true, remote_attendees=true, breakout_groups=true, large_meeting=false | provides: d, a, b, f]
   ```  
   This delegates device activation to the predefined logic in `device-enablement-by-attribute`, ensuring compliance with attribute-based rules.

## Verification
- Confirm devices `d`, `a`, `b`, and `f` are enabled based on the specified attributes.  
- Ensure no extraneous devices are activated.

## Constraints / Guardrails
- Relies on the accuracy of the `device-enablement-by-attribute` skill's attribute-to-device mapping.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.

## Output
- A list of enabled devices matching the required attribute conditions: `d`, `a`, `b`, and `f`.
