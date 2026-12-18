---
name: multi-select-mr04-r14
description: |
  Skill: Provisional Device Requirements for Large Meetings with Breakout Groups (with main lighting delegation)
---

### Skill: Provisional Device Requirements for Large Meetings with Breakout Groups  
**Supported Rules**:  
- [reuse skill: main-lighting-enabling | provides: Main lighting]  
- `b` (Door occupancy sign): Required for large groups to indicate room usage.  
- `e` (Lectern amplification): Enabled for large groups to ensure auditory clarity.  
- `f` (Shared whiteboard link): Required for breakout groups to enable collaboration.  

**Evidence**:  
- The trajectory enabled `b`, `e`, and `f` for a large group with breakout groups, with main lighting enabled via the delegated skill.  
- `c` (Projector) and `d` (Video conferencing terminal) were not enabled, aligning with the absence of a presentation (`presentation = false`) and no remote attendees (`remote_attendees = false`).  

**Unresolved Alternatives**:  
- **Device `b` (Door occupancy sign)**: The policy might require it for large groups, but its necessity could depend on unobserved factors (e.g., venue rules).  
- **Device `e` (Lectern amplification)**: Its inclusion might relate to breakout group communication needs, but could also be a default for large meetings.  

**Excluded Possibilities**:  
- **Training session (`training = false`)** rules out devices like `c` or `d`, which are tied to training.  
- **No presentation (`presentation = false`)** rules out the projector (`c`).  

**Applicability**:  
This rule applies to large meetings with breakout groups and no training/presentation. It does not establish an "always" or "never" rule for other scenarios.
