---
name: multi-select-mr12-r10
description: |
  Enables shared whiteboard link (f) for breakout groups by reusing dedicated skill
---

### Provisional Skill:  
**When breakout_groups is true, the shared whiteboard link (f) is required.** This is supported by the observation that the trajectory failed to include device `f` despite the explicit mention of breakout groups in the request. The failure to enable `f` (which was not attempted in the steps) directly correlates with the task_success being false.  

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: shared whiteboard link (f)]  
2. **Verify** the device is active in the final on-list.  

**Inputs / Expected Context**  
- `breakout_groups` = true  
- No conflicting attribute overrides (e.g., no explicit exclusion of whiteboard links)

**Verification**  
Confirm "f" is included in the `on` array after calling `ready()`.

**Constraints / Guardrails**  
- Only activates when `breakout_groups` is true.  
- Does not apply to scenarios without breakout groups (e.g., large meetings without splits).  
- Relies on the shared-whiteboard-link-for-breakout-groups skill to handle device enablement and verification.
