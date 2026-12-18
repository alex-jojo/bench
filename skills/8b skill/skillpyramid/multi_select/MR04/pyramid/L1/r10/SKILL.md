---
name: multi-select-mr04-r10
description: |
  Provisional Skill: Training with Presentation and No Remote Attendees
---

### Provisional Skill: Training with Presentation and No Remote Attendees  
**Supported Rules:**  
- **Required Devices:** `b` (Door occupancy sign), `e` (Lectern amplification), `f` (Shared whiteboard link), and `c` (Projector) when `training` is true and `presentation` is true.  
- **Excluded Devices:** `d` (Video conferencing terminal) when `remote_attendees` is false.  

**Evidence from Trajectory R10:**  
- Enabled `d` (Video conferencing terminal) despite `remote_attendees` being false, which is inconsistent with the policy.  
- Missed `c` (Projector), which is critical for a presentation, leading to a failed final check.  
- `b`, `e`, and `f` were correctly enabled, aligning with the setup for a small in-person training session.  

**Unresolved Alternatives:**  
- **Possibility:** `y` (Decorative lights) might be optional, but the trajectory included it without clear justification.  
- **Rule Exclusion:** The absence of `c` (Projector) in the final on-list directly caused failure, confirming its necessity for a presentation.  

**Applicability:**  
This rule applies when `training` is true, `presentation` is true, `remote_attendees` is false, and `large_meeting` is false. It does not apply to sessions without a presentation or with remote attendees.  

**Citations:**  
- Trajectory R10: Enabled `d` (unnecessary) and omitted `c` (necessary), resulting in task failure.  
- Policy: Devices are required based on attributes, not names.

## Workflow
1. [reuse skill: main-lighting-enabling | when: any meeting | provides: main lighting]  
2. If `training` is true and `presentation` is true: enable `c` (Projector).  
3. Enable `b` (Door occupancy sign), `e` (Lectern amplification), and `f` (Shared whiteboard link) unconditionally.  
4. If `remote_attendees` is false: exclude `d` (Video conferencing terminal).  

## Verification
- Main lighting (a) must be in the on-list via the reused skill.  
- `c` (Projector) must be enabled when `training` and `presentation` are true.  
- `b`, `e`, and `f` must be present.  
- `d` must be excluded when `remote_attendees` is false.  

## Constraints / Guardrails
- Cannot omit `b`, `e`, or `f` for any valid configuration.  
- `c` is conditional on `training` and `presentation`.  
- `d` is excluded when `remote_attendees` is false.  
- No attributes (e.g., `training`, `remote_attendees`) influence the necessity of main lighting (handled by the reused skill).
