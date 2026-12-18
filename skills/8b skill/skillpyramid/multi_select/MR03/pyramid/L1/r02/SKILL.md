---
name: multi-select-mr03-r02
description: |
  Skill: Device Requirements for Training with Remote Attendees and Breakout Groups
---

### Skill: Device Requirements for Training with Remote Attendees and Breakout Groups

**Supported Rules**  
For a training session (`training = true`) with remote attendees (`remote_attendees = true`) and breakout groups (`breakout_groups = true`):  
- **Delegate to reusable rule set**:  
  [reuse skill: device-requirements-based-on-attribute-specific-triggers | when: training = true and remote_attendees = true and breakout_groups = true | provides: attribute-triggered device configuration]

**Evidence**  
- **Inclusion**:  
  - The referenced skill ensures `d` (Video conferencing terminal) is enabled for `remote_attendees = true` and `f` (Shared whiteboard link) for `breakout_groups = true`.  
  - `a` (Main lighting) is enabled via `training = true`, aligning with the referenced skill's logic.  
- **Exclusion**:  
  - `c` (Projector) remains excluded when `presentation = false`, as validated by the referenced skill's exclusion rules.  
- **Unresolved**:  
  - The role of `b` (Door occupancy sign) depends on venue policy, but the referenced skill enables it for `training = true`.  

**Citations**  
- Trajectory `R02`: Steps 1–5 validate alignment with the referenced skill's attribute-based logic.  
- Reward values confirm exclusion of `c` when `presentation = false`.
