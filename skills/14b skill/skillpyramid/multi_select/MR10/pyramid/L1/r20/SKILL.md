---
name: multi-select-mr10-r20
description: |
  Provisional Skill for Instance R20 with Reused Video Conferencing Rule
---

### Provisional Skill for Instance R20

**Supported Rules:**
- **Shared whiteboard link (f)** is **required when breakout_groups = true** (observed here). Enabling `f` was rewarded (step 3), confirming its necessity.
- **Main lighting (a)** is **required when large_meeting = true** (observed here). Enabling `a` was rewarded (step 1), confirming its necessity.
- **Projector (c)** is **required when presentation = true** (observed here). This device was **not enabled** in the trajectory, leading to task failure. The absence of `c` in the on-list (`[a, d, f]`) caused the failure despite correct inclusion of `a`, `d`, and `f`.

**Unresolved Cases:**
- The necessity of **lectern amplification (e)** or **door occupancy sign (b)** is **untested** in this case. No evidence supports or rules out their inclusion.
- The policy does not explicitly confirm whether **main lighting (a)** is required for `large_meeting = true` in all cases (only this instance supports it).

**Excluded Possibilities:**
- **Decorative lights (y)** and **background music (x)** are **not required** in this scenario. No evidence supports their inclusion, and their absence does not affect task success.

**Citations:**
- Reward for `a` (step 1), `d` (step 2), and `f` (step 3) confirms their inclusion in the required set.
- Task failure (`outcome.task_success = false`) despite correct inclusion of `a`, `d`, and `f` indicates missing `c` (projector) for `presentation = true`.

## Workflow
1. [reuse skill: enable-video-conferencing-for-remote-attendees | when: remote_attendees = true | provides: enable device d]
2. Enable device `a` (Main lighting) when `large_meeting = true` using `enable_device("a")`
3. Enable device `f` (Shared whiteboard link) when `breakout_groups = true` using `enable_device("f")`
4. If `presentation = true`, enable device `c` (Projector) using `enable_device("c")`

## Verification
- Confirm devices `a`, `d`, `f` (and `c` if `presentation = true`) appear in the final on-list
- Ensure no other devices are enabled for this condition
- Validate task success by confirming all required devices are enabled
