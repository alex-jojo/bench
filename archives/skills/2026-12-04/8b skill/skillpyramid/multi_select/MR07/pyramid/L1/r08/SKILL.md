---
name: multi-select-mr07-r08
description: |
  Skill: Device Configuration Rules for Meeting Setup with Reuse
---

### Skill: Device Configuration Rules for Meeting Setup with Reuse

**Supported Rules:**
1. **Remote Attendees (remote_attendees = true):** Devices `a` and `b` must be **on**.  
   - *Evidence:* In the trajectory, `a` and `b` were explicitly turned on, earning reward points, and the final state included them. This aligns with `remote_attendees` being true, suggesting they support remote participation (e.g., cameras, audio systems).

2. **Large Meeting (large_meeting = true):** Devices `d` and `e` must be **on**.  
   - *Evidence:* `d` and `e` were already on initially and remained on in the final state. Their persistence matches the requirement for large meetings (e.g., main display, lighting).

3. **Breakout Groups (breakout_groups = true):**  
   [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups = true | provides: ensures devices a and b are on]  
   - *Evidence:* This rule delegates to the shared atomic skill for consistent device state management when breakout groups are active.

4. **Breakout Groups (breakout_groups = false):** Device `f` must be **off**.  
   - *Evidence:* `f` was explicitly turned off, earning a reward. This aligns with `breakout_groups` being false, implying no need for breakout room equipment.

**Unresolved Alternatives:**  
- Device `f` might serve other purposes (e.g., general use), but the evidence rules out its necessity when breakout groups are absent.  
- The role of `c` (not modified in the trajectory) remains untested; it could be irrelevant or tied to unspecified conditions.  

**Exclusion:**  
- The initial state included `f` as on, but the policy required it to be off, confirming that `breakout_groups = false` overrides its default state.  

**Applicability:**  
These rules apply when `remote_attendees`, `large_meeting`, and `breakout_groups` are known. Other attributes (e.g., `training`) are not explicitly linked to device states in this trajectory.  

**Trajectory Reference:**  
- Episode `R08` (steps 1–4) demonstrates the rules in action, with reward points confirming correct device adjustments.
