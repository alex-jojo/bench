---
name: multi-select-mr12-r17
description: |
  Skill: Device Requirements for Large Meetings with Presentations and Breakout Groups
---

### Skill: Device Requirements for Large Meetings with Presentations and Breakout Groups

**Supported Rules:**  
- **Main lighting (a)** is always required.  
- **Door occupancy sign (b)** is required for large meetings (`large_meeting = true`).  
- **Projector (c)** is required for presentations (`presentation = true`).  
- **Shared whiteboard link (f)** is required when `breakout_groups = true` (delegated to `shared-whiteboard-link-for-breakout-groups`).  

**Unresolved Alternatives:**  
- **Lectern amplification (e)** may be required for presentations, but the evidence does not confirm this. The user’s trajectory did not enable it, and the task failed, leaving ambiguity.  

**Evidence Cited:**  
- Enabled `b` (door sign) and `c` (projector) received rewards, aligning with `large_meeting` and `presentation` attributes.  
- The final on-list included unnecessary devices (`f`, `y`), causing task failure. However, `f` is explicitly required for breakout groups per the shared part rule.  

**Untested Possibility:**  
- Whether `e` (lectern amplification) is required for presentations remains unresolved.  

**Applicability:**  
This skill applies to scenarios where `large_meeting = true`, `presentation = true`, and `breakout_groups = true`.  

[reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: Shared whiteboard link (f)]  

## Workflow  
1. **Enable "Main lighting" (a)** unconditionally.  
2. **Enable "Door occupancy sign" (b)** if `large_meeting = true`.  
3. **Enable "Projector" (c)** if `presentation = true`.  
4. **Delegate "Shared whiteboard link" (f)** to `shared-whiteboard-link-for-breakout-groups` when `breakout_groups = true`.  
5. **Verify** all enabled devices are in the final on-list.  

## Constraints / Guardrails  
- Only enables `f` when `breakout_groups = true`.  
- Does not apply to scenarios without breakout groups.  
- No dependencies on other devices beyond specified rules.
