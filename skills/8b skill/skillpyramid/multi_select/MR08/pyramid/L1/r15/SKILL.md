---
name: multi-select-mr08-r15
description: |
  Skill: Device Requirements for Training with Remote Attendees (reused video conferencing terminal)
---

### Skill: Device Requirements for Training with Remote Attendees  
**Supported Rules**:  
- **Required Devices**:  
  - `a` (Main lighting) — Always required for visibility.  
  - `b` (Door occupancy sign) — Required for training sessions to indicate room status.  
  - `c` (Projector) — Required for training sessions to display content.  
  - `d` (Video conferencing terminal) — Enabled via reused skill when `remote_attendees` is true.  
  - `e` (Lectern amplification) — Required for training sessions to ensure audio clarity.  

- **Excluded Devices**:  
  - `x` (Background music) and `y` (Decorative lights) are **not required** in this context. Their inclusion in the on-list caused the task failure, confirming they are unnecessary here.  

**Unresolved Alternatives**:  
- **Possibility**: `x` or `y` might be required in other scenarios (e.g., events with specific ambiance needs).  
- **Evidence Rules Out**: In this case, the absence of a presentation (`presentation` is false) and the small-group, no-breakout setup (`breakout_groups` is false) eliminates the need for non-essential audio/visual elements.  

**Applicability**:  
This rule set applies to **training sessions** with `remote_attendees` = true, `large_meeting` = false, and `breakout_groups` = false.  

**Citations**:  
- Trajectory `R15`: Enabling `x` and `y` resulted in a reward of 0, confirming they are not required.  
- Final on-list included `x` and `y`, leading to task failure (`task_success` = false).  
- Initial request explicitly states no presentation and no breakout groups.

## Workflow
1. [reuse skill: video-conferencing-terminal-for-remote-attendees | when: remote_attendees = true | provides: enables device d]  
2. Enable device `a` (Main lighting) for visibility.  
3. Enable device `b` (Door occupancy sign) to indicate room status for training.  
4. Enable device `c` (Projector) to display content.  
5. Enable device `e` (Lectern amplification) for audio clarity.  
6. Exclude `x` (Background music) and `y` (Decorative lights) to avoid task failure.  

## Verification
- Confirm device `d` is enabled via the reused skill when `remote_attendees` is true.  
- Ensure devices `a`, `b`, `c`, and `e` are enabled as required.  
- Validate `x` and `y` are excluded from the on-list to prevent task failure.  

## Constraints / Guardrails
- Only enables `d` through the reused skill when `remote_attendees` is explicitly true.  
- Maintains exclusion of `x` and `y` to align with historical task failure evidence.  
- Does not override other device rules tied to different attributes (e.g., `training`, `large_meeting`).
