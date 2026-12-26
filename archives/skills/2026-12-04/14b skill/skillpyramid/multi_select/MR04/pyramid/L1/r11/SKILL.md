---
name: multi-select-mr04-r11
description: |
  Provisional Skill: Room Setup for Booking R11 with breakout-group delegation
---

### Provisional Skill: Room Setup for Booking R11

**Supported Rules (Observations):**  
- **Remote attendees (true) + Presentation (true):** Device `b` was turned on and earned a reward (ID: R11, Step 1). This suggests `b` may be required for remote presentations.  
- **Large meeting (true) + Breakout groups (true):** Devices `d`, `e`, and `f` were activated (Steps 3–5). However, the final state (`a,b,d,e,f`) failed task success, indicating this combination may not fully align with the target policy.  
- **Initial state correction:** Device `c` was turned off (Step 2), possibly due to its presence in the initial `on` list (`c` was initially on but not in the final target).  

**Excluded Possibilities (Evidence):**  
- **Device `y` (initially on):** Turned off (Step 5), but this action earned a reward. If `y` were required for the booking (e.g., for large meetings or breakout groups), this would contradict the target. However, the failure of task success does not confirm this exclusion definitively.  
- **Device `c`:** Turned off, but the booking includes `breakout_groups` (true), which might require `c` to be on. This remains unresolved.  

**Unresolved Alternatives:**  
- The failure of task success (R11) implies the final state (`a,b,d,e,f`) did not meet the target, but the exact required configuration is unknown.  
- The role of `f` (kept on) and `a` (initially on, unchanged) in large meetings or breakout groups is unverified.  
- No evidence confirms whether `d` and `e` are strictly tied to `large_meeting` or if their activation was a misstep.  

**Applicability:**  
This skill applies to bookings with `presentation: true`, `remote_attendees: true`, and `breakout_groups: true`. However, the exact device dependencies for `large_meeting` and `breakout_groups` remain ambiguous.  

**Citations:**  
- R11: Steps 1–5 show device toggles and rewards.  
- Task success failure (R11) indicates the final state did not meet the target.

## Workflow
1. [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: device f activation]
2. For `remote_attendees: true` and `presentation: true`, ensure device `b` is on (observed in R11 Step 1).
3. For `large_meeting: true`, activate devices `d`, `e` as observed in R11 Steps 3–5, but verify against target policy.
4. Correct initial state by turning off device `c` if present in the initial `on` list (R11 Step 2).
5. Confirm all device states match the target policy before calling `ready()`.

## Verification
- Device `f` must be in the on-list when `breakout_groups` is true (delegated to breakout-groups-enable-f).
- Device `b` must be on for `remote_attendees: true` and `presentation: true`.
- Devices `d` and `e` should be activated for `large_meeting: true`, but their exact requirements remain unverified.
- Device `c` must be off if initially on but not in the target state.

## Constraints / Guardrails
- This skill relies on breakout-groups-enable-f for `breakout_groups`-dependent device `f` activation.
- Other attributes (presentation, remote_attendees, training, large_meeting) are handled independently but may conflict with breakout-group requirements.
- Task success failure (R11) indicates unresolved conflicts in device configurations for `large_meeting` and `breakout_groups` combinations.
