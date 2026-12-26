---
name: multi-select-mr07-r13
description: |
  Provisional Skill for Instance R13 with lighting delegation
---

### Provisional Skill for Instance R13

**Supported Rules**  
When the conditions are:  
- `presentation = true`  
- `remote_attendees = true`  
- `training = true`  
- `large_meeting = false`  
- `breakout_groups = false`  

The required devices are **b (Door occupancy sign), c (Projector), d (Video conferencing terminal), and e (Lectern amplification)**. This is based on the successful trajectory where these devices were enabled and confirmed as correct. Main lighting (a) is now managed through a shared capability.

**Applicability**  
This rule applies to scenarios with a **training session**, **presentation**, **remote attendees**, and **no breakout groups**. The inclusion of `b (Door occupancy sign)` may be tied to ensuring the room is prepared for both in-person and remote participation, though its necessity is not explicitly explained by the attributes alone.  

**Unresolved Alternatives**  
- **Untested Possibilities**:  
  - Whether `b (Door occupancy sign)` is required in all training sessions or only when remote attendees are present.  
- **Ruled Out by Evidence**:  
  - Devices `f (Shared whiteboard link)`, `x (Background music)`, and `y (Decorative lights)` are not required in this case, as they were not enabled in the successful trajectory.  

**Caveats**  
A single example cannot establish universal rules. For instance, `b (Door occupancy sign)` might be required for other reasons (e.g., venue policy) not captured by the attributes. Future observations are needed to confirm or refine these inferences.  

**Trajectory Reference**  
- **ID**: R13  
- **Observations**: Enabled devices `a, b, c, d, e` and confirmed readiness with `ready()` resulted in `task_success = true`.

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room setup | provides: main lighting enabled]
2. Enable device "b" (Door occupancy sign) using enable_device("b")
3. Enable device "c" (Projector) using enable_device("c")
4. Enable device "d" (Video conferencing terminal) using enable_device("d")
5. Enable device "e" (Lectern amplification) using enable_device("e")
6. Confirm readiness with ready() call

## Verification
- The on-list must contain "b, c, d, e" (Door occupancy sign, Projector, Video conferencing terminal, Lectern amplification) before calling ready()
- The device status shows "a" as enabled through the reused skill
- No reward feedback is required for this atomic action

## Constraints / Guardrails
- Main lighting activation is delegated to enable-main-lighting-on-room-ready; this skill only handles additional devices
- Cannot be used to disable main lighting once enabled
- Only applicable during initial room setup, not for dynamic adjustments during meetings

## Output
Devices "b, c, d, e" (Door occupancy sign, Projector, Video conferencing terminal, Lectern amplification) are enabled and confirmed ready, with main lighting managed through the shared capability
