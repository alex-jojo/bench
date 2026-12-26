---
name: multi-select-mr09-r01
description: |
  Ensures breakout group setup with device x off via reusable subskill
---

### Provisional Skill: Breakout Group Setup Rule  
**Rule:** When `breakout_groups` is true, ensure devices **a** and **b** are **on**, and devices **d** and **x** are **off**. This is inferred from the successful trajectory (R01), where these adjustments aligned with the booking's `breakout_groups: true` attribute.  

**Observations:**  
- The initial state had devices **b**, **d**, and **x** on. After setting **a** to on and **d/x** to off, the final state matched the target (a, b on; d, x off). The task succeeded, and rewards were earned for correcting **d** and **x**.  
- The policy likely prioritizes **a** and **b** for breakout groups, while **d** and **x** are excluded.  

**Unresolved Alternatives:**  
- Other attributes (e.g., `training`, `large_meeting`) might influence device states in different scenarios.  
- The policy could involve additional rules (e.g., `remote_attendees` affecting audio devices), but this example does not test those.  

**Excluded Possibility:**  
- The initial state of **b** being on was correct, so the policy does not require **b** to be toggled in this case.  

**Caveat:** This rule applies only to the observed case. Generalization requires further evidence.

**Workflow**  
1. Check if `breakout_groups` is true.  
2. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
3. Ensure device **a** is on.  
4. Ensure device **d** is off.  
5. Ensure device **b** is on.  

**Verification**  
- Confirm device x is off via the reused skill's output.  
- Confirm devices **a** and **b** are on, and device **d** is off in the final on-list.  

**Constraints / Guardrails**  
- Only applies when `breakout_groups` is true.  
- Assumes device x is part of the device catalog.  
- Device **d** state is explicitly managed in this skill.  
- Does not affect other devices or attributes.
