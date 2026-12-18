---
name: multi-select-mr08-r19
description: |
  Adjusts device selection for large meetings with breakout groups and no presentation, incorporating remote attendee support
---

# Adjusted Device Selection for Large Meetings with Breakout Groups

## Purpose
Enables essential devices for large meetings with breakout groups and no presentation, including remote attendee support through a reusable video conferencing terminal skill.

## When to Use
- When `large_meeting = true`, `breakout_groups = true`, and `presentation = false`.  
- Additionally, when `remote_attendees = true` to enable the video conferencing terminal via a shared skill.

## Inputs / Expected Context
- A request indicating `large_meeting = true`, `breakout_groups = true`, `presentation = false`, and optionally `remote_attendees = true`.

## Workflow
1. Check if `remote_attendees = true`.  
   - If true:  
     ```text
     [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: video conferencing terminal]
     ```  
     (Device `d` is enabled through the shared skill)  
   - If false: Proceed to step 2.  
2. Enable **Main lighting (a)**, **Door occupancy sign (b)**, and **Shared whiteboard link (f)**.  
3. Do not enable **Decorative lights (y)** or **Lectern amplification (e)**.  

## Verification
- Confirm devices `a`, `b`, `f`, and optionally `d` are enabled in the on-list.  
- Ensure no unnecessary devices (`y`, `e`) are included.  
- Validate that the reuse reference for `d` is only active when `remote_attendees = true`.

## Constraints / Guardrails
- Only applies when `large_meeting = true`, `breakout_groups = true`, and `presentation = false`.  
- The reuse reference for `d` is explicitly tied to `remote_attendees = true` and does not override other device rules.  

## Output
- Devices `a`, `b`, `f`, and optionally `d` are enabled, indicating the room is configured for large meetings with breakout groups and remote attendee support.
