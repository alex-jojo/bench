---
name: multi-select-mr07-r03
description: |
  Provisional Skill for Instance R03 with reused main lighting activation
---

### Provisional Skill for Instance R03

**Supported Rules:**
- **When `presentation` is true, `shared whiteboard link` (f) is required.**  
  *Evidence:* The task failed after enabling `a`, `c`, and `e` but not `f`, indicating that the missing `f` caused the failure. The initial request explicitly mentioned a presentation, which likely necessitates the whiteboard link for collaborative training.

- **When `training` is true, `lectern amplification` (e) is required.**  
  *Evidence:* The first valid enable of `e` earned a reward, confirming its necessity for training sessions.

- **When `presentation` is true, `projector` (c) is required.**  
  *Evidence:* The reward for enabling `c` confirms its role in supporting presentations.

- **`Main lighting` (a) is required in this context.**  
  *Evidence:* The reward for enabling `a` suggests it is a standard requirement, possibly for general room readiness during training sessions.

**Unresolved Cases:**
- **Is `main lighting` (a) always required?**  
  *Untested Possibility:* The reward for enabling `a` might reflect a venue-specific default (e.g., lighting is always on), but this could be overridden in other scenarios (e.g., dim lighting for presentations). No evidence rules this out.

**Excluded Possibilities:**
- **`Video conferencing terminal` (d) is not required.**  
  *Evidence:* The request specified all attendees are in person (`remote_attendees` is false), so `d` is explicitly unnecessary.

**Alternative Explanations:**
- The failure might have been due to an incomplete set of devices (e.g., missing `f`), but the exact required set is not fully confirmed by this single episode. Other attributes (e.g., `large_meeting` or `breakout_groups`) were not triggered here, so their influence remains untested.

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room is ready | provides: main lighting enabled]
2. Enable device "c" (Projector) using enable_device("c") if `presentation` is true
3. Enable device "e" (Lectern amplification) using enable_device("e") if `training` is true
4. Enable device "f" (Shared whiteboard link) using enable_device("f") if `presentation` is true
5. Confirm the on-list contains all required devices before calling ready()

## Verification
- The on-list must contain "a" (Main lighting), "c" (Projector), "e" (Lectern amplification), and "f" (Shared whiteboard link) as appropriate for the meeting type
- The device status shows "a" as enabled through the reused skill
- No reward feedback is required for the reused main lighting activation
