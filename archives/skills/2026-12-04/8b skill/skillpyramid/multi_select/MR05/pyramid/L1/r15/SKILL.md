---
name: multi-select-mr05-r15
description: |
  Skill: Device Configuration Based on Booking Attributes
---

### Skill: Device Configuration Based on Booking Attributes  
**Supported Rules:**  
1. **Remote Attendees (remote_attendees = true)** → **Device x must be on**.  
   - *Evidence:* In this instance, `remote_attendees` was true, but device `x` was turned off during the setup. The final state included `x` as off, which likely violated the policy. The task failed, suggesting that `x` should have remained on.  
   - *Unresolved Alternative:* Could `x` be off if breakout_groups is true? However, `breakout_groups` was false here, so this scenario does not apply.  

2. **Training (training = true)** → **Devices a, b, c, e must be on**.  
   - *Evidence:* All four devices (`a`, `b`, `c`, `e`) were explicitly turned on during the setup. The task success was false, but this step sequence aligns with the training attribute.  
   - *Unresolved Alternative:* Could other devices (e.g., `d`, `f`) be required based on `large_meeting`? While `large_meeting` was true, the initial state already had `d` and `f` on, and no changes were made to them. This does not contradict the rule but leaves ambiguity.  

**Excluded Possibility:**  
- **Device x being off** when `remote_attendees` is true **is invalid** in this context. The trajectory’s failure confirms this.  

**Unresolved Cases:**  
- The policy’s rules for `large_meeting` (true) and `breakout_groups` (false) remain unclear. For example, why were `d` and `f` left on if they were not explicitly required?  
- Could the initial state (`d`, `f`, `x` on) have already satisfied the target state, making the setup redundant? The task failure suggests otherwise.  

**Citation:**  
- Trajectory ID: R15.  
- Observations: Device `x` was turned off despite `remote_attendees` being true, leading to task failure. Devices `a`, `b`, `c`, `e` were activated as per training.

## Workflow  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a, b on; d, x off]  
2. If `remote_attendees = true`, ensure device `x` is on.  
3. If `training = true`, activate devices `a`, `b`, `c`, and `e`.  
4. Confirm final states match the target configuration before calling `ready()`.  

## Verification  
- Final `on` list must include **a** and **b** (if breakout_groups = true), **x** (if remote_attendees = true), and **a**, **b**, **c**, **e** (if training = true).  
- Reward points are earned for toggling **a** (on), **b** (on), **d** (off), **x** (off), and other attribute-specific devices.  

## Constraints / Guardrails  
- **Prerequisite:** Use `device-configuration-breakout-groups` first when `breakout_groups = true` to ensure foundational device states.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `large_meeting`).
