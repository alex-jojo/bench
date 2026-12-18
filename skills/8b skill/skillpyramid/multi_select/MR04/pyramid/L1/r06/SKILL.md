---
name: device-setup-presentations-remote
description: |
  Skill for enabling devices in presentations with remote attendees
---

### Skill: Device Setup for Presentations with Remote Attendees

**Rule:** When `presentation` is true, `remote_attendees` is true, and `large_meeting` is false, the required devices are:  
- **d** (Video conferencing terminal) — for remote participation and presentation sharing.  
- **c** (Projector) — for displaying the presentation.  
- **a** (Main lighting) — always required for visibility.  
- **b** (Door occupancy sign) — to indicate the room is in use.  

**Applicability:** This rule applies to small groups (`large_meeting = false`) with a presentation and remote attendees. It excludes `training` and `breakout_groups` since the task specifies a regular meeting (`training = false`) and no splitting into groups (`breakout_groups = false`).  

**Unresolved Alternatives:**  
- The inclusion of **b** (Door occupancy sign) is not explicitly tied to any attribute in the policy, but the trajectory’s success suggests it is required in this setup.  
- **f** (Shared whiteboard link) was not enabled, but its absence may depend on the absence of `breakout_groups` or other untested factors.  

**Evidence:**  
- Trajectory **R06** enabled **d, c, a, b** and achieved a successful outcome.  
- Rewards for each correct enable (steps 1–4) confirm these devices are required.  
- The final `ready()` call validated the setup.  

**Excluded Possibilities:**  
- **e** (Lectern amplification) and **x** (Background music) were not required, as the task does not mention audio needs or ambiance.  
- **f** (Shared whiteboard link) was omitted, consistent with `breakout_groups = false`.  

**Workflow:**  
1. [reuse skill: main-lighting-enabling | when: any meeting setup | provides: main lighting activation]  
2. Enable device **d** (Video conferencing terminal) for remote participation.  
3. Enable device **c** (Projector) for presentation display.  
4. Enable device **b** (Door occupancy sign) to indicate room usage.  
5. Confirm readiness with `ready()`.  

**Verification:**  
- Main lighting (a) must be in the on-list via the reused skill.  
- Devices **d, c, b** must be enabled as per the workflow.  
- Final `ready()` call confirms all required devices are active.  

**Constraints / Guardrails:**  
- This skill requires `presentation = true`, `remote_attendees = true`, and `large_meeting = false`.  
- Cannot be used for training sessions or breakout groups.  
- Relies on the universal `main-lighting-enabling` skill for baseline lighting.
