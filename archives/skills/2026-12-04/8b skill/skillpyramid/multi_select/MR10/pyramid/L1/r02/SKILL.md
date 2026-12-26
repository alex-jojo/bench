---
name: multi-select-mr10-r02
description: |
  Configures devices for training sessions with large groups and breakout groups by reusing shared activation logic
---

### Device Configuration for Training Sessions with Large Groups and Breakout Groups  
**Rule:** When `training` is true, `large_meeting` is true, and `breakout_groups` is true, the devices **b** and **d** should be **on**, while **a** and **x** should be **off**.  

**Observations Establishing Applicability:**  
- In this instance, the booking attributes match the rule's conditions (`training`: true, `large_meeting`: true, `breakout_groups`: true).  
- The user successfully turned **b** on (reward 1) and **x** off (reward 1), aligning with the rule. The final on-list included **b** and **d**, suggesting **d** was already correct or required.  
- The task failed despite these changes, indicating **additional devices** or **state mismatches** not addressed.  

**Unresolved Alternatives:**  
1. **Missing Devices:** The final on-list only includes **b** and **d**. The policy might require other devices (e.g., **c**, **e**) based on unobserved rules.  
2. **Incorrect Initial State:** The initial on-list included **a**, **d**, and **x**. While **a** was turned off, **d** was already on, but the task failed, possibly due to **d** needing to be off.  
3. **Policy Ambiguity:** The rule might depend on untested combinations (e.g., `breakout_groups` requiring **additional switches**).  

**Excluded Possibility:**  
- The rule **does not apply** to bookings without `training` or `large_meeting` (e.g., small meetings or non-training sessions).  

**Note:** This rule is **not universally confirmed**. A single episode cannot establish an "always" or "never" rule. Further testing is required to validate or refine the skill.  

**Cited Evidence:** Trajectory ID `R02`, steps 2–4 (reward 1 for **b** and **x** adjustments), and the final `ready()` call with `task_success`: false.

[reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: a and b on, y off]

**Workflow**  
1. [reuse skill: activate-a-b-deactivate-y]  
2. Turn on device **d** if it is off  
3. Turn off device **x** if it is on

**Verification**  
- Confirm `a` and `b` are on (via reused skill)  
- Confirm `y` is off (via reused skill)  
- Confirm `d` is on  
- Confirm `x` is off  

**Constraints / Guardrails**  
- Only applies when `training`, `large_meeting`, and `breakout_groups` are all true  
- Relies on `activate-a-b-deactivate-y` for core device state enforcement  
- Does not modify devices outside the specified set (a, b, d, x, y)  
- Preserves existing rules for other attribute combinations  

**Output**  
- Devices 'a' and 'b' are on (via reused skill)  
- Device 'y' is off (via reused skill)  
- Device 'd' is on  
- Device 'x' is off
