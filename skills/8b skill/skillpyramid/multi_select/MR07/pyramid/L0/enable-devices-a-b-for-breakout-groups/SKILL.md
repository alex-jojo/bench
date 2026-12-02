---
name: enable-devices-a-b-for-breakout-groups
description: |
  Ensures devices 'a' and 'b' are on when breakout_groups is true
---

### Skill: Enable Devices A and B for Breakout Groups

**Purpose**  
Activates devices **a** and **b** when `breakout_groups` is true, as required by multiple booking configurations.

**When to Use**  
This rule applies specifically when `breakout_groups: true`, regardless of other attributes like `training`, `large_meeting`, or `remote_attendees`.

**Inputs / Expected Context**  
- The booking attribute `breakout_groups` must be true.  
- The current room state may have devices **a** and **b** in any initial state.

**Workflow**  
1. Check if `breakout_groups` is true.  
2. If true, ensure devices **a** and **b** are explicitly turned **on**.  
3. Leave all other devices unchanged unless specified by other rules.  

**Verification**  
- Confirm devices **a** and **b** are in the `on` state after execution.  
- No other devices should be altered unless required by separate rules.  

**Constraints / Guardrails**  
- This rule is **narrower** than broader skills (e.g., r01, r03, r04) and does not override their additional requirements.  
- Does not handle device states for other attributes like `training` or `large_meeting`.  

**Output**  
- Devices **a** and **b** are guaranteed to be **on** when `breakout_groups` is true.

[reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups: true | provides: device activation for breakout groups]
