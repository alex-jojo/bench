---
name: multi-select-mr04-r20
description: |
  Provisional Skill: Breakout Group Configuration with Shared Device Enablement
---

### Provisional Skill: Breakout Group Configuration with Shared Device Enablement

**Supported Rules:**
- When `breakout_groups` is **true**, devices **a** and **c** are **required to be on** (observed in trajectory R20, steps 1–2).  
- When `breakout_groups` is **true**, devices **x** and **y** are **required to be off** (observed in trajectory R20, steps 3–4).  

**Applicability:**  
These rules apply to the current booking attributes where `breakout_groups: true`. The evidence from this episode suggests that **a** and **c** are essential for breakout group setup, while **x** and **y** are not needed in this configuration.  

**Unresolved Alternatives:**  
- The inclusion of `presentation: true`, `remote_attendees: true`, and `training: true` in this booking may interact with device states, but their specific roles are **not tested** here. For example, `remote_attendees` could imply additional requirements for video/audio devices not observed in this case.  
- The absence of `large_meeting: true` may influence device requirements, but this is **not confirmed** (e.g., `large_meeting: false` could mean fewer devices are needed, but this is not directly tested here).  

**Evidence:**  
- Trajectory R20: `breakout_groups: true` → devices **a**, **c** turned on; **x**, **y** turned off (steps 1–4).  
- Task success confirms the final state was correct for this booking.  

## Workflow
1. Check if `breakout_groups` is true in the booking attributes  
2. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f is on]  
3. If device a is off, turn it on using set_device("a", true)  
4. If device c is off, turn it on using set_device("c", true)  
5. If device x is on, turn it off using set_device("x", false)  
6. If device y is on, turn it off using set_device("y", false)  

## Verification
- Device a and c must be on, x and y must be off when `breakout_groups` is true  
- Device f must be in on-list when `breakout_groups` is true (ensured by reused skill)  

## Constraints / Guardrails
- This rule only applies when `breakout_groups` is true  
- Other attributes (presentation, remote_attendees, training, large_meeting) do not affect this specific requirement  
- This skill reuses breakout-groups-enable-f to handle device f configuration  
- Device f state is validated through the shared skill, not directly in this skill  

## Output
Device a and c must be on, x and y must be off when breakout_groups is true, with device f state managed through the shared breakout-groups-enable-f skill.
