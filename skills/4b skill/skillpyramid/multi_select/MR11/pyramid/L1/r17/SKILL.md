---
name: multi-select-mr11-r17
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that **Main lighting (a)**, **Projector (c)**, **Lectern amplification (e)**, and **Shared whiteboard link (f)** are required for the booking. These align with the conditions:  
- **Presentation (true)** necessitates a projector (c) and lectern amplification (e).  
- **Large meeting (true)** requires main lighting (a).  
- **No training (false)** and **no breakout groups (false)** rule out video conferencing (d) and door occupancy sign (b).  

**Unresolved alternatives:**  
- **Shared whiteboard link (f)** is enabled but not explicitly required by the request. While a presentation might imply a whiteboard, the evidence does not confirm this, leaving it as an untested possibility.  
- **Door occupancy sign (b)** is enabled despite **remote_attendees (false)**, which rules it out.  

**Supported rules:**  
- **Presentation (true)** → Projector (c) and Lectern amplification (e) are required.  
- **Large meeting (true)** → Main lighting (a) is required.  
- **Remote_attendees (false)** → Video conferencing terminal (d) is unnecessary.  
- **Breakout_groups (false)** → No additional group-specific devices are needed.  

**Untested possibility:**  
The **Shared whiteboard link (f)** may be required for the presentation, but the evidence does not definitively confirm this, leaving it unresolved.  

**Final on-list:** ["a", "c", "e", "f"] (task failed due to extra devices d and b).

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

## Verification
- Confirm that devices a, b, c, e are enabled when training, large_meeting, and breakout_groups conditions are met.
- Validate that no unnecessary devices (d, f) are included in the final on-list.

## Constraints / Guardrails
- Only enable devices specified in the shared skill when conditions are met.
- Do not include devices not explicitly required by the attributes.

## Output
Expected result: ["a", "b", "c", "e"] when training=true, large_meeting=true, and breakout_groups=false.
