---
name: room-setup-training-breakout-groups
description: |
  Configures devices for training sessions with breakout groups using attribute-based logic
---

### Skill: Room Setup for Training with Breakout Groups  
**Supported Rules:**  
1. **Training sessions** and **breakout groups** trigger device state adjustments via attribute-based logic.  
2. **Devices `a` and `d`** are **always on** (initially on and not modified).  

**Applicability:**  
- These rules apply when `training = true` and `breakout_groups = true`.  
- Delegates device state determination to a shared atomic skill.  

**Unresolved Alternatives:**  
- Could `a` and `d` be conditionally required (e.g., based on `presentation`)? The evidence does not clarify.  
- Could `f` or `y` depend on other attributes (e.g., `large_meeting`)? Not tested in this instance.  

**Evidence:**  
- **Inclusion:** The trajectory shows `b` and `f` were activated, `y` was deactivated, and `a`, `d` remained on.  
- **Exclusion:** No evidence rules out other attributes (e.g., `presentation` or `remote_attendees`) affecting device states.  
- **Untested:** Rules for `large_meeting` or `remote_attendees` are not evaluated here.  

**Caveat:** This skill is derived from a single example and may not generalize to all scenarios.

## Workflow
1. [reuse skill: set-device-states-by-attributes | when: training = true and breakout_groups = true | provides: attribute-driven device configuration]  
2. Confirm completion with `ready()` when all required devices match the final on-list.  

## Verification
- Confirm devices match the final on-list after attribute-based rules are applied.  
- Ensure no device is left in an incorrect state (e.g., `x` must be off for `large_meeting`).  

## Constraints / Guardrails
- Only use attributes explicitly defined in the booking context (`presentation`, `remote_attendees`, etc.).  
- Avoid modifying devices not covered by the attribute rules.  
- If multiple rules apply to a device, prioritize the most specific attribute combination.
