---
name: multi-select-mr04-r10
description: |
  Provisional Skill for Room Setup with Reused Breakout Group Handling
---

### Provisional Skill for Room Setup with Reused Breakout Group Handling

**Supported Rule:**  
When `presentation`, `training`, `large_meeting`, and `breakout_groups` are all **true**, devices **a**, **b**, **d**, and **f** should be **on**. This is inferred from the successful toggling of these devices in trajectory **R10** (steps 1–3), which earned rewards for setting them to their target states. The final call to `ready()` was made with these devices on, but the task still failed, suggesting the configuration may be incomplete or incorrect.

**Applicability:**  
This rule applies to scenarios with the same combination of attributes: presentation, training, large group size, and breakout groups. It assumes that the required devices (a, b, d, f) are sufficient for such a setup, but further validation is needed.

**Unresolved Cases:**  
- **Untested Possibility:** Device **x** might still need to be **on** (it was turned off in step 3, but the task failed). The initial state included **x** as on, and its exclusion might have contributed to the failure.  
- **Excluded Possibility:** The configuration with **a, b, d, f** on and **x** off is **not sufficient** for the booking conditions, as confirmed by the `task_success: false` outcome.  

**Alternative Explanations:**  
- A missing device (e.g., **g** or **h**) might be required for large meetings with breakout groups.  
- The `presentation` and `training` attributes might require additional devices not addressed here.  

**Citations:**  
- Trajectory **R10** (steps 1–3) shows rewards for setting **a**, **b**, **d**, and **f**.  
- Final `ready()` call in **R10** failed despite these devices being on, indicating incomplete or incorrect configuration.

## Workflow
1. Check if `presentation`, `training`, `large_meeting`, and `breakout_groups` are all **true** in the booking attributes.
2. If `breakout_groups` is **true**, [reuse skill: breakout-groups-enable-f | when: breakout_groups is true | provides: device f is on].
3. Set devices **a**, **b**, and **d** to **on** using `set_device` calls.
4. Confirm all required devices (a, b, d, f) are on in the updated on-list.
5. Call `ready()` when all devices are in the target state.

## Verification
- Device **f** must be in the on-list when `breakout_groups` is true (verified via reuse of `breakout-groups-enable-f`).
- Devices **a**, **b**, and **d** must be on as per the original rule.
- Task success depends on all devices being correctly configured and `ready()` called.

## Constraints / Guardrails
- This rule only applies when `presentation`, `training`, `large_meeting`, and `breakout_groups` are all **true**.
- The breakout_groups condition is delegated to `breakout-groups-enable-f` for device **f**.
- Other attributes (e.g., `remote_attendees`) do not affect this specific configuration.
