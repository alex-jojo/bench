---
name: multi-select-mr05-r03
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When `presentation` is true and `breakout_groups` is true, devices `a`, `b`, and `c` should be on, while `f` and `y` should be off.**  

#### Observations:  
- In this episode (`R03`), the booking attributes included `presentation: true`, `breakout_groups: true`, and `large_meeting: true`.  
- The user turned on `a`, `b`, and `c` (initially off) and turned off `f` and `y` (initially on). The final on-list was `["a", "b", "c", "e"]`, but `task_success` was false.  

#### Inclusion Evidence:  
- The user’s actions (turning on `a`, `b`, `c`) earned rewards, suggesting these devices may be required for `presentation` or `breakout_groups`.  
- Turning off `f` and `y` (initially on) also earned rewards, implying they might not be required in this context.  

#### Exclusion Evidence:  
- The final state (`["a", "b", "c", "e"]`) did not meet the target, indicating that the setup was incomplete or incorrect. Device `e` was left on (initially on), which may or may not be required.  

#### Unresolved Alternatives:  
- The failure to achieve `task_success` means this setup is insufficient. Other devices (e.g., `d`, `g`, or `h`) or additional conditions (e.g., `large_meeting: true`) might require further adjustments.  
- The role of `e` (left on) is unclear—it may be required for `presentation` or `large_meeting`, but its status in the final on-list did not ensure success.  

#### Applicability:  
This rule applies to bookings with `presentation: true` and `breakout_groups: true`. However, it is **provisional** and requires validation with additional episodes sharing the same attributes.  

#### Cited Trajectory:  
- `R03`: Final on-list `["a", "b", "c", "e"]` with `task_success: false`.
