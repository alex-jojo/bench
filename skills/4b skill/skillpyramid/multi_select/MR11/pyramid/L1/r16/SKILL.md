---
name: multi-select-mr11-r16
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory enabled devices `d` (Video conferencing terminal), `f` (Shared whiteboard link), `b` (Door occupancy sign), and `c` (Projector), then called `ready`. The outcome was a failure, indicating the on-list lacked the exact required devices.  

**Supported Rules:**  
1. **Training session (training = true)** requires the **projector (c)** for presentations.  
2. **Remote attendees (remote_attendees = true)** necessitate the **video conferencing terminal (d)**.  
3. **Breakout groups (breakout_groups = true)** imply the **shared whiteboard link (f)** for collaboration.  
4. **Presentation (presentation = true)** likely requires **lectern amplification (e)** for audio support, though this was untested in the trajectory.  

**Excluded Possibility:**  
The **door occupancy sign (b)** is not required, as the trajectory included it unnecessarily. The evidence does not support its necessity for the given context.  

**Unresolved Alternative:**  
Whether **lectern amplification (e)** is required for the presentation remains untested. While the presentation is planned, the trajectory omitted `e`, leading to a failed task. The policy emphasizes basing decisions on evidence, not assumptions, so `e`’s necessity is unresolved.  

**Key Trajectory ID:**  
`R16` (steps 1–5) enabled `d`, `f`, `b`, `c`, and called `ready`, but missed `e`, resulting in a failed task.

# Multi-Select MR11 R16

## Purpose
Enables devices based on training session attributes, with a focus on remote attendees and breakout groups.

## When to Use
When training is true, remote_attendees is true, and breakout_groups is true.

## Inputs / Expected Context
- training: true
- remote_attendees: true
- breakout_groups: true

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[enable_device "d"]
[enable_device "f"]
[ready()]

## Verification
Confirm the on-list includes devices `a`, `b`, `c`, `d`, `e`, and `f` before calling `ready`.

## Constraints / Guardrails
- Only enable devices explicitly required by the attributes.
- Do not include unnecessary devices like `b` (door occupancy sign) unless required by policy.
- Ensure `e` (lectern amplification) is included if presentation is planned, but only if evidence supports it.

## Output
A complete list of enabled devices matching the required setup for the training session with remote attendees and breakout groups.
