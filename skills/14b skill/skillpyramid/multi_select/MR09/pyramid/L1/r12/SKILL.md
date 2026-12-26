---
name: multi-select-mr09-r12
description: |
  Provisional Skill for Instance R12 with reused video conferencing logic
---

### Provisional Skill for Instance R12

**Supported Rules:**  
When `presentation = true` and `remote_attendees = true`, the required devices include:  
- **a (Main lighting)**  
- **b (Door occupancy sign)**  
- **c (Projector)**  
- **d (Video conferencing terminal)**  

**Applicability:**  
This rule applies to the conditions in the initial request: a small group (`large_meeting = false`), no training (`training = false`), no breakout groups (`breakout_groups = false`), and a presentation with remote attendees. The successful on-list in this episode confirms these four devices as required under these attributes.

**Unresolved Alternatives:**  
- **Untested possibilities:** It is unclear if `b (Door occupancy sign)` is required in cases without remote attendees or presentations. The evidence here does not exclude its use in other scenarios.  
- **Excluded possibilities:** The trajectory rules out the necessity of `e (Lectern amplification)` or `f (Shared whiteboard link)` in this specific case, as they were not enabled and the task succeeded.  

**Citations:**  
- Trajectory R12: Enabled `a`, `b`, `c`, `d` and succeeded (`task_success = true`).  
- Observation: `remote_attendees = true`, `presentation = true`, `training = false`, `large_meeting = false`, `breakout_groups = false`.  

**Note:** This rule is provisional and based on a single example. Further data is needed to confirm if these devices are universally required for `presentation ∧ remote_attendees` or if exceptions exist.

## Workflow
1. Enable device `a` (Main lighting) using `enable_device("a")`
2. Enable device `b` (Door occupancy sign) using `enable_device("b")`
3. Enable device `c` (Projector) using `enable_device("c")`
4. [reuse skill: enable-video-conferencing-when-remote | when: remote_attendees = true | provides: enable device d]

## Verification
Confirm devices `a`, `b`, `c` are enabled in the on-list and the reuse reference for device `d` is triggered when `remote_attendees` is true. No reward for enabling when `remote_attendees` is false.

## Constraints / Guardrails
- Only applicable when `presentation = true` and `remote_attendees = true`
- Device `d` is only enabled via the reused skill when `remote_attendees` is explicitly true
- Does not apply to meetings without remote attendees or without presentations
