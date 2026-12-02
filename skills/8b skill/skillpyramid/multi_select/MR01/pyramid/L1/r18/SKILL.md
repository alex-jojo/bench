---
name: multi-select-mr01-r18
description: |
  Adjusts devices based on breakout_groups attribute using shared configuration logic
---

### Provisional Skill:  
**When `breakout_groups` is true, delegates device configuration to shared attribute-driven rules.**  

### Observations and Rationale:  
- **Evidence for the rule**: In the trajectory (R18), `breakout_groups` is true, and the initial state includes `c` and `e` as on. The user did not turn them off, and the final state retained them as on. The task failed (`task_success`: false), suggesting that leaving `c` and `e` on was incorrect. This aligns with the hypothesis that `breakout_groups` requires these devices to be off.  
- **Policy alignment**: The policy mandates device states based on attributes. If `breakout_groups` implies splitting into smaller groups, the main room devices (`c` and `e`) might be unnecessary, requiring them to be off.  
- **Unresolved alternatives**:  
  - **Untested possibility**: Could `c` and `e` be required for breakout groups (e.g., as breakout room equipment)? The evidence does not confirm this, as the trajectory does not include such devices.  
  - **Excluded possibility**: The failure could stem from other devices (e.g., `d` or `g`) not being adjusted, but no such devices are mentioned in the trajectory.  

### Key Constraints:  
- A single example cannot confirm a universal rule. This skill applies only to the observed conditions (`breakout_groups`: true, `large_meeting`: true, `remote_attendees`: true).  
- The policy may vary for other combinations of attributes (e.g., `breakout_groups`: false).  

[reuse skill: attribute-driven-device-configuration | when: breakout_groups is true | provides: attribute-driven device state adjustments]

## Purpose  
Configure room devices when breakout groups are enabled by delegating to attribute-driven rules.  

## When to Use  
- When `breakout_groups` is true  
- When explicit device deactivation (e.g., `f/y`) is not required  

## Inputs / Expected Context  
- Current device states (on-list)  
- Booking attributes: `breakout_groups`, `large_meeting`, `remote_attendees`, `presentation`, `training`  

## Workflow  
1. Check if `breakout_groups` is true.  
2. If true, invoke `[reuse skill: attribute-driven-device-configuration | when: breakout_groups is true | provides: attribute-driven device state adjustments]` to adjust device states.  
3. Apply policy rules to toggle devices one at a time, confirming each change via `ready()`.  
4. Final verification: Ensure `c` and `e` are off (per observed failure pattern) and other devices follow shared logic.  

## Verification  
- Confirm `c` and `e` are off when `breakout_groups` is true  
- Validate device states match policy rules for active attributes  

## Constraints / Guardrails  
- Relies on `attribute-driven-device-configuration` for core logic  
- Cannot resolve conflicts between attributes (e.g., `breakout_groups` vs. `training`)  
- Preserves task-specific logic for attribute combinations  

## Output  
- Updated device states compliant with booking attributes and venue policy for breakout groups
