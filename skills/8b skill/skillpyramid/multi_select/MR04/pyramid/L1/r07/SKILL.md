---
name: room-setup-training-breakout-groups
description: |
  Configure room devices for training sessions with breakout groups using attribute-based rules
---

**Skill: Room Setup for Training with Breakout Groups**  
**Rules:**  
1. **Delegate Device Logic:** Use [reuse skill: set-device-states-by-attributes | when: training and breakout_groups | provides: attribute-driven device states] to handle core device state determination.  
2. **Adjust Initial State:** Explicitly turn off device `e` if it was initially on (observed in trajectories as an incorrect state).  
3. **Exclude Unrelated Devices:** Avoid setting device `y` to on, as its activation did not earn a reward, indicating it is not required for this configuration.  

**Applicability:**  
- Applies to bookings with `training: true` and `breakout_groups: true`.  
- Validates against the initial state (`d`, `e`, `f`) and adjusts based on observed rewards.  

**Unresolved Alternatives:**  
- **Device `d`:** Retained in final setup (with `f`) may depend on untested conditions.  

**Workflow:**  
1. Call [reuse skill: set-device-states-by-attributes] to apply attribute-based device rules.  
2. Check initial state of device `e`: if on, call `set_device("e", false)`.  
3. Confirm completion by calling `ready()` when all required devices match the target state.  

**Verification:**  
- Confirm devices match the final on-list after applying attribute-based rules and adjustments.  
- Ensure device `e` is off if initially on.  

**Constraints / Guardrails:**  
- Only use attributes explicitly defined in the booking context (`training`, `breakout_groups`).  
- Avoid modifying devices not covered by the attribute rules (e.g., `y`).  
- If multiple rules apply to a device, prioritize the most specific attribute combination.  

**Output:**  
- A list of devices in the correct state based on booking attributes and explicit adjustments.
