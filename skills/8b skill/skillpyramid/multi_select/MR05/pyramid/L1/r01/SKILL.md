---
name: multi-select-mr05-r01
description: |
  Skill: Device Enablement for Large Meetings with Breakout Groups
---

### Skill: Device Enablement for Large Meetings with Breakout Groups

**Supported Rules:**  
1. **Large Meeting (large_meeting = true):**  
   - [reuse skill: base-devices-setup | when: large_meeting = true | provides: main lighting and door sign]  
   - **Unresolved Alternative:** Projector (`c`) may be required for breakout groups, but evidence does not confirm this.  

2. **Breakout Groups (breakout_groups = true):**  
   - **Untested Possibility:** Shared whiteboard link (`f`) might be needed for group collaboration, but no explicit evidence rules it out.  
   - **Excluded Device:** Video conferencing terminal (`d`) is unnecessary when `remote_attendees = false` (as in this case).  

3. **No Training/No Presentation:**  
   - **Excluded Device:** Lectern amplification (`e`) and decorative lights (`y`) are not required.  

**Evidence from Trajectory (R01):**  
- Enabled `b` (door sign) and `a` (lighting) correctly for large groups via the shared skill.  
- Enabled `d` (video conferencing) and `x` (music) unnecessarily, as `remote_attendees = false` and music is optional.  
- Failed to enable `c` (projector) or `f` (whiteboard link), which could be critical for breakout groups.  

**Unresolved Cases:**  
- Whether `c` (projector) is required for breakout groups (no explicit policy guidance).  
- Whether `f` (whiteboard link) is necessary for collaboration in breakout groups.  

**Applicability:**  
This rule set applies to large meetings with breakout groups and no remote attendees. Devices like `d` and `x` should be excluded, while `c` and `f` remain untested but plausible.
