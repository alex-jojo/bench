---
name: device-x-off-breakout-groups
description: |
  Ensures device x is off when breakout_groups is true
---

### Device X Off for Breakout Groups  
**Rule:** When `breakout_groups` is true, device x must be off.  

**Purpose**  
Enforces the policy that device x is excluded from breakout group setups.  

**When to Use**  
- `breakout_groups` attribute is explicitly true.  

**Inputs / Expected Context**  
- Booking observation with `breakout_groups: true`.  
- Initial device state of x (may be on or off).  

**Workflow**  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off state]  
2. Check if `breakout_groups` is true.  
3. If true, ensure device x is off.  
4. If x is on, set it to off.  

**Verification**  
- Confirm device x is off in the final on-list.  
- No reward is earned for this action, as it corrects an initial incorrect state.  

**Constraints / Guardrails**  
- Only applies when `breakout_groups` is true.  
- Does not affect other devices or attributes.  
- Assumes device x is part of the device catalog.  

**Output**  
- Device x is off, aligning with the policy for breakout group setups.
