---
name: device-enablement-for-training-with-breakout-groups
description: |
  Enables devices for training sessions with breakout groups, including shared whiteboard link
---

**Skill: Device Enablement for Training with Breakout Groups**  
**Supported Rules:**  
- **Always Required:** `c` (Projector) when `training` is true and `presentation` is true.  
- **Conditional on Attributes:**  
  - `a` (Main lighting) is required if `training` is true and `presentation` is true (ensures visibility for slides/activities).  
  - `b` (Door occupancy sign) is required for in-person training sessions (`remote_attendees` false) to indicate room usage.  

**Workflow**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: enable device f]  
2. Enable `a`, `b`, and `c` based on attribute conditions.  
3. Call `ready()` to confirm setup.  

**Verification**  
- Confirm "a", "b", "c" are included in the `on` array.  
- Verify "f" is present if `breakout_groups` = true.  

**Constraints / Guardrails**  
- Only activates for in-person training (`remote_attendees` false).  
- Breakout group support is delegated to the shared whiteboard link skill.  
- Does not apply to scenarios without breakout groups.  

**Output**  
Devices `a`, `b`, `c`, and optionally `f` (for breakout groups) are enabled, confirming readiness for training sessions with breakout groups.
