---
name: multi-select-mr04-r06
description: |
  Provisional Skill for Instance R06 with breakout-group delegation
---

### Provisional Skill for Instance R06

**Supported Rule:**  
When `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all **true**, devices **a**, **b**, **d**, **e**, and **f** should be **on**, while **c** and **x** should be **off**.

**Evidence for Inclusion:**  
- The trajectory turned off **c** (initially on) and turned on **d**, **e** (initially off), earning rewards for these changes.  
- **x** was turned on but earned **0 reward**, suggesting it was not part of the target state.  
- The final `ready()` call failed (`task_success: false`), implying **x** was incorrectly on or another device was missing.  

**Evidence for Exclusion:**  
- **c** was explicitly turned off (rewarded), indicating it should be off under these conditions.  
- **x** being on in the final state likely violates the target configuration, as the task failed despite all other changes.  

**Unresolved Alternatives:**  
- A single example cannot confirm whether **x** is **never** required or **sometimes** required under different attribute combinations.  
- The role of **a** and **b** (always on) might depend on other attributes not tested here (e.g., `presentation`).  

**Applicability:**  
This rule applies to bookings with `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` all **true**. Other combinations may require different device states.  

**Cited Trajectory:**  
- R06: `booking` attributes and `steps` show the observed device states and rewards.

## Workflow
1. Check if `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all **true** in the booking attributes
2. If device **c** is on, turn it off using `set_device("c", false)`
3. If device **d** is off, turn it on using `set_device("d", true)`
4. If device **e** is off, turn it on using `set_device("e", true)`
5. [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f enabled]
6. Confirm devices **a**, **b**, **d**, **e**, **f** are on and **c**, **x** are off in the updated on-list

## Verification
- Device **c** must be off, **x** must be off when `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all **true**
- Devices **a**, **b**, **d**, **e**, **f** must be on (with **f** managed via breakout-groups-enable-f)
- Task success requires all devices to match the target state

## Constraints / Guardrails
- This rule only applies when `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all **true**
- Device **f** state is managed exclusively by breakout-groups-enable-f when `breakout_groups` is true
- Other attributes (presentation) do not affect this specific configuration
