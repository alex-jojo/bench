---
name: multi-select-mr11-r02
description: |
  **Provisional Skill:**
---

Based on the trajectory, the required devices for the booking are **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, and **e (Lectern amplification)**.  

**Evidence for inclusion:**  
- **Presentation (true)** necessitates **c (Projector)** and **e (Lectern amplification)**.  
- **Remote attendees (true)** require **d (Video conferencing terminal)**.  
- **Large meeting (true)** may justify **a (Main lighting)** for adequate illumination.  
- **Door occupancy sign (b)** is enabled in the trajectory, though its necessity is not explicitly tied to the facts (e.g., remote attendees or presentation).  

**Evidence for exclusion:**  
- **Shared whiteboard link (f)** and **background music (x)** are not enabled, and the request does not mention whiteboarding or ambient music.  
- **Decorative lights (y)** are not required, as the request specifies a "regular meeting" without aesthetic lighting needs.  

**Unresolved alternatives:**  
- **Door occupancy sign (b)** could be required for accessibility or policy compliance, but the trajectory does not provide evidence to confirm this.  
- **Lectern amplification (e)** is enabled for the presentation, but a smaller group or non-lectern setup could theoretically omit it.  

**Applicability of rules:**  
- **Presentation (true)** → **c (Projector)** and **e (Lectern amplification)** are required.  
- **Remote attendees (true)** → **d (Video conferencing terminal)** is required.  
- **Large meeting (true)** → **a (Main lighting)** is assumed required.  
- **Breakout_groups (false)** and **training (false)** do not influence device selection.  

**Untested possibility:**  
The **door occupancy sign (b)** could be required for accessibility or policy compliance, but the trajectory does not provide evidence to confirm this.

# Training with Large Meeting Fixed Devices

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: multi-select-mr11-r02 | when: remote_attendees=true | provides: d]

## Verification
- Confirm devices a, b, c, e are enabled via the fixed devices skill.  
- Check if remote_attendees is true; if so, enable d via the remote attendees workflow.  

## Constraints / Guardrails
- Only enable devices explicitly tied to the facts or policy.  
- Do not assume device necessity without explicit evidence.  

## Output
Expected result: a, b, c, e (from fixed devices skill) plus d (if remote_attendees is true).
