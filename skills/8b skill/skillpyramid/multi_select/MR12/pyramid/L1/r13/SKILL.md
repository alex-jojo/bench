---
name: device-enablement-for-training-with-remote-attendees
description: |
  Enables essential devices for training sessions with remote attendees and breakout groups
---

### Device Enablement for Training with Remote Attendees  
**Rules:**  
- **Required devices:**  
  - `d` (Video conferencing terminal) **always** (for remote attendees).  
  - `b` (Door occupancy sign) **if** `training = true`.  
  - `a` (Main lighting) **always**.  
- **Conditional device:**  
  - `f` (Shared whiteboard link) **if** `breakout_groups = true` (reused from shared-whiteboard-link-for-breakout-groups).  
- **Excluded devices:**  
  - `c` (Projector) **never** required here (no presentation).  

**Applicability:**  
Valid for small groups (`large_meeting = false`), training sessions (`training = true`), and remote attendees (`remote_attendees = true`).  

**Workflow:**  
1. [reuse skill: shared-whiteboard-link-for-breakout-groups | when: breakout_groups = true | provides: shared whiteboard link]  
2. Enable "Video conferencing terminal (d)" always for remote attendees.  
3. Enable "Door occupancy sign (b)" if training is true.  
4. Enable "Main lighting (a)" always.  
5. Verify all devices are correctly enabled.  

**Inputs / Expected Context:**  
- `training = true`  
- `remote_attendees = true`  
- `large_meeting = false`  
- `breakout_groups = true` (optional, triggers shared whiteboard link)  

**Verification:**  
Confirm "d", "b", "a", and "f" (if applicable) are included in the `on` array after calling `ready()`.  

**Constraints / Guardrails:**  
- Only activates when `training = true`, `remote_attendees = true`, and `large_meeting = false`.  
- If `breakout_groups = true`, enables "f" via shared-whiteboard-link-for-breakout-groups.  
- No dependencies on other devices (e.g., lighting or occupancy signs) beyond specified rules.  

**Output:**  
The required devices for training with remote attendees are enabled, including "Shared whiteboard link (f)" if breakout groups are active.
