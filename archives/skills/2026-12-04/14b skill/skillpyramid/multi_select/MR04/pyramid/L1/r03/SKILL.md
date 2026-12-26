---
name: multi-select-mr04-r03
description: |
  Provisional Skill for Room Setup (Instance R03)
---

### Provisional Skill for Room Setup (Instance R03)

**Supported Rules:**
- When **presentation** is true, **large_meeting** is true, and **breakout_groups** is true, devices **a**, **b**, and **f** should be on.  
  *Evidence:* In trajectory R03, these devices were turned on, and the task failed despite this configuration. This suggests they may be part of the required setup, but the failure indicates additional conditions or devices might be involved.  
  *Update:* Device **f** is now managed via [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: enable device f].

**Excluded Possibilities:**
- Devices **e** and **y** are not required when **presentation** is true and **remote_attendees** is false.  
  *Evidence:* Turning them off in R03 earned no reward (suggesting they were not required), and the task failure does not contradict this exclusion.

**Unresolved Alternatives:**
- The policy might require additional devices (e.g., **e** or **y**) for **breakout_groups** or **large_meeting**, or other attributes (e.g., **training**) might influence device states.  
  *Observation:* Task failure in R03 implies the final on-list (`["a", "b", "f"]`) did not fully satisfy the policy, but the exact missing requirements remain unclear.  

**Applicability:**  
This rule applies to bookings with `presentation: true`, `large_meeting: true`, and `breakout_groups: true`. Other attributes (e.g., `training`, `remote_attendees`) are not tested here.  

**Caveat:**  
A single example cannot establish an "always" or "never" rule. Further data is needed to confirm whether `a`, `b`, and `f` are sufficient or if additional devices are required for this configuration.

## Workflow
1. Confirm `presentation: true`, `large_meeting: true`, and `breakout_groups: true` in the booking attributes.
2. [reuse skill: breakout-groups-enable-f | when: breakout_groups=true | provides: enable device f]
3. Ensure devices **a** and **b** are on (follow internal logic for their activation).
4. Verify the final on-list includes **a**, **b**, and **f**.

## Verification
- Device **f** must be in the on-list when `breakout_groups` is true (verified via reuse reference).
- Devices **a** and **b** must be on as per internal logic.
- Task success depends on all required devices being on and no extraneous devices being active.

## Constraints / Guardrails
- This rule only applies when `presentation`, `large_meeting`, and `breakout_groups` are all true.
- Device **f**'s activation is delegated to the `breakout-groups-enable-f` skill.
- Other attributes (e.g., `training`, `remote_attendees`) are not tested here and may influence additional requirements.
