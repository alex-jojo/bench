---
name: multi-select-mr02-r18
description: |
  Skill: Large Meeting Setup for In-Person Attendance with Reused Lighting
---

### Skill: Large Meeting Setup for In-Person Attendance  
**Supported Rule:**  
When `large_meeting` is true, and `remote_attendees` is false (all in-person), the required devices are:  
- **"b" (Door occupancy sign)**: Indicates room usage for large groups.  
- **"e" (Lectern amplification)**: Provides audio support for in-person large groups, even without a presentation.  

**Applicability:**  
This rule applies to large in-person meetings without training, presentations, or remote attendees. Breakout groups do not trigger additional device requirements in this case.  

**Unresolved Alternative:**  
Breakout groups might require additional devices (e.g., "f" Shared whiteboard link), but this example does not confirm or refute it. The success of the setup without these devices does not rule out their necessity in other scenarios.  

**Evidence:**  
- Trajectory **R18** enabled "a", "b", and "e" for a large in-person meeting with breakout groups.  
- The final `ready()` call succeeded, confirming these devices as required.  
- No reward was given for enabling "c" (Projector) or "d" (Video conferencing terminal), suggesting they are unnecessary here.  

**Limitation:**  
This rule is derived from a single example and cannot establish an "always" or "never" pattern. Other configurations may vary.

## Purpose
Provides setup for large in-person meetings by reusing main lighting requirements and enabling essential devices for occupancy and audio support.

## When to Use
- When `large_meeting` is true
- When `remote_attendees` is false
- When `training` is false
- When `presentation` is false

## Inputs / Expected Context
- Meeting size (`large_meeting` boolean)
- Session type (`training` boolean)
- Attendance mode (`remote_attendees` boolean)
- Presentation requirement (`presentation` boolean)

## Workflow
1. [reuse skill: main-lighting-required | when: large_meeting is true | provides: main lighting activation for visibility]
2. Enable device `b` (Door occupancy sign) to indicate room usage for large groups.
3. Enable device `e` (Lectern amplification) for audio support in large in-person gatherings.

## Verification
- Confirm device `b` and `e` are enabled in the on-list
- Confirm main lighting is enabled via the reused skill
- No reward is given for enabling other devices

## Constraints / Guardrails
- Only applies to large in-person meetings without remote attendees
- Assumes main lighting is already handled by the reused skill
- Must be combined with other skills for complete device setups

## Output
- Main lighting enabled via reused skill
- Door occupancy sign (`b`) and lectern amplification (`e`) enabled for large in-person meetings
