---
name: multi-select-mr07-r12
description: |
  Provisional Skill for Training Booking Setup with Lighting Delegation
---

### Provisional Skill for Training Booking Setup with Lighting Delegation

**Supported Rules:**
- **Always required:**  
  - `b` (Door occupancy sign)  
  - `c` (Projector)  
  - `d` (Video conferencing terminal)  
  - `e` (Lectern amplification)  
  - [reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]

**Applicability:**  
These devices are required for any training session (`training = true`) with a presentation (`presentation = true`) and remote attendees (`remote_attendees = true`). The presence of `large_meeting = true` and `breakout_groups = false` does not alter this set.  

**Excluded Devices:**  
- `f` (Shared whiteboard link) and `y` (Decorative lights) are **not required** in this context. Enabling them results in extra devices, causing task failure.  

**Unresolved Alternatives:**  
- The role of `f` (Shared whiteboard link) in training sessions remains ambiguous. While the reward for enabling `f` was `0` in this episode, its necessity for other training scenarios (e.g., with breakout groups) is untested.  
- `y` (Decorative lights) is explicitly excluded here but may be conditionally required for non-training events or specific aesthetic requirements.  

**Evidence:**  
- Rewards for `b`, `c`, `d`, and `e` confirm their inclusion in the required set.  
- The failure of the episode (`task_success = false`) and the `0` reward for `f` and `y` confirm their exclusion.  
- Trajectory `R12` (steps 1–7) shows that enabling `f` and `y` added unnecessary devices to the on-list.  

**Note:** A single episode cannot establish universal rules. Further testing is needed to confirm the role of `f` in other training scenarios.

---

# Multi-Select MR07-R12

## Purpose
Configure required devices for training sessions with presentations and remote attendees using a shared lighting activation capability

## When to Use
For training sessions (`training = true`) that include presentations (`presentation = true`) and remote attendees (`remote_attendees = true`)

## Inputs / Expected Context
- Training session confirmation (`training = true`)
- Presentation requirement (`presentation = true`)
- Remote attendees (`remote_attendees = true`)
- No specific constraints on `large_meeting` or `breakout_groups`

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness confirmation | provides: main lighting activation]
2. Enable device `b` (Door occupancy sign) using enable_device("b")
3. Enable device `c` (Projector) using enable_device("c")
4. Enable device `d` (Video conferencing terminal) using enable_device("d")
5. Enable device `e` (Lectern amplification) using enable_device("e")
6. Confirm room readiness using ready()

## Verification
- The on-list must contain:  
  - "a" (Main lighting) via reuse reference  
  - "b" (Door occupancy sign)  
  - "c" (Projector)  
  - "d" (Video conferencing terminal)  
  - "e" (Lectern amplification)  
- Device status shows all required devices as enabled  
- No extra devices (`f` or `y`) should be present

## Constraints / Guardrails
- Only applicable for training sessions with presentations and remote attendees  
- Cannot be used for non-training events or sessions without presentations  
- Must be executed in the specified order with no extra device enables  
- Reuse reference must be executed before other device enables

## Output
All required devices for training sessions with presentations and remote attendees are enabled and ready for use
