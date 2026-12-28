---
name: multi-select-mr11-r06
description: |
  **Provisional Skill:**
---

For a booking with `large_meeting` (true), `remote_attendees` (true), and `breakout_groups` (true), the required devices are **video conferencing terminal (d)**, **main lighting (a)**, **shared whiteboard link (f)**, and **door occupancy sign (b)**.  

**Supported Rules:**  
- **Remote attendees (true)** necessitate **video conferencing terminal (d)**.  
- **Large meeting (true)** implies **main lighting (a)** is always required.  
- **Breakout groups (true)** justify **shared whiteboard link (f)** for collaborative work.  
- **Door occupancy sign (b)** is untested but enabled in the trajectory, possibly due to venue policy, not attribute-driven logic.  

**Rules Out:**  
- **Projector (c)** and **lectern amplification (e)** are excluded because `training` and `presentation` are false.  

**Unresolved Alternatives:**  
- **Door occupancy sign (b)** may be a venue-specific requirement, not directly tied to the attributes.  
- **Shared whiteboard link (f)** could alternatively be replaced by individual whiteboards for breakout groups, but the trajectory confirms the shared link as sufficient.  

**Trajectory Evidence:**  
- Enabled devices: `d`, `b`, `a`, `f` (trajectory ID: R06, steps 1–4).  
- Final `ready()` confirmed success (outcome: `task_success`: true).  

**Conclusion:** The trajectory confirms the necessity of `d`, `a`, and `f` based on attributes, while `b` remains an untested venue-specific requirement.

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
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]

## Verification
- Confirm that devices a, b, c, e are enabled when training=true, large_meeting=true, and breakout_groups=false.
- Validate that the `ready()` call is successful with the correct device set.

## Constraints / Guardrails
- Only enable devices as per the reuse skill's conditions.
- Do not override venue-specific requirements for device b.

## Output
- Enabled devices: a, b, c, e when training=true, large_meeting=true, and breakout_groups=false.
- Additional devices (d, f) enabled based on remote_attendees and breakout_groups attributes.
