---
name: multi-select-mr07-r20
description: |
  Provisional Skill for Instance R20 with lighting delegation
---

### Provisional Skill for Instance R20

**Supported Rules:**  
- **Door occupancy sign (b)** is required when `large_meeting` is true.  
- **Lectern amplification (e)** is required when `large_meeting` is true.  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true.  

**Observations from Trajectory R20:**  
- Enabled `b`, `e`, and `f` (rewarded 1 for each) during the episode.  
- Enabled `x` (background music) and `y` (decorative lights) (rewarded 0 for both), which were not required.  
- Final `ready()` call failed, indicating the on-list included unnecessary devices (`x`, `y`).  

**Unresolved Alternatives:**  
- The inclusion of `e` (lectern amplification) for `large_meeting` is supported by the reward, but the policy does not explicitly link amplification to large groups. This could be an untested possibility.  
- The exclusion of `d` (video conferencing terminal) and `c` (projector) is consistent with `remote_attendees` and `presentation` being false.  

**Excluded Possibilities:**  
- `x` (background music) and `y` (decorative lights) are not required for `large_meeting` with `breakout_groups`.  

**Conclusion:**  
[reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting activation]  
Enable `b`, `e`, and `f` for `large_meeting` and `breakout_groups`. Avoid `x` and `y`. Unresolved: Whether `e` is strictly tied to `large_meeting` or another attribute.  

**Citations:**  
- Trajectory R20: `a`, `b`, `e`, `f` rewarded; `x`, `y` unrewarded.  
- Outcome: Task failure due to extra devices (`x`, `y`).

## Workflow
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting (a)]
2. Enable device "b" (Door occupancy sign) when `large_meeting` is true
3. Enable device "e" (Lectern amplification) when `large_meeting` is true
4. Enable device "f" (Shared whiteboard link) when `breakout_groups` is true
5. Confirm the on-list contains exactly the required devices before calling ready()

## Verification
- The on-list must contain "a" (Main lighting) via reuse reference, "b", "e", and "f" (when applicable) before calling ready()
- The device status shows "a" as enabled through the shared skill
- No reward feedback is required for main lighting activation
