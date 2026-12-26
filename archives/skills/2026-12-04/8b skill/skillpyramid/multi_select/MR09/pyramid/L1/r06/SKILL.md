---
name: multi-select-mr09-r06
description: |
  Skill: Device Configuration for Training with Breakout Groups (revised)
---

### Skill: Device Configuration for Training with Breakout Groups (revised)  
**Supported Rules:**  
1. **Training sessions require device `d` (projector) to be on** (confirmed by reward 1 when `d` was set to true).  
2. **Device `c` (possibly a secondary display) should be off** during training with breakout groups (confirmed by reward 1 when `c` was turned off).  

**Applicability:**  
- **Training (`training=True`) and breakout groups (`breakout_groups=True`) activate rules for `d` and `c`.**  
- **Device `x` (additional monitor) is managed by the `device-x-off-breakout-groups` skill** when `breakout_groups` is true.  

**Unresolved Alternatives:**  
- **Device `x`’s role remains ambiguous** (trajectory ID R06, step 3). The reward of 0 when enabling `x` could indicate either:  
  - It was not required by the policy, or  
  - It was already on initially (initial_on included `x`?), or  
  - The policy permits `x` to be on or off under these conditions.  

**Evidence Cited:**  
- Reward 1 for disabling `c` (step 1) and enabling `d` (step 2) confirms their relevance.  
- Reward 0 for enabling `x` (step 3) and final task failure (task_success=False) suggest policy non-compliance or redundancy.  

**Limitation:** A single episode cannot confirm "always" or "never" rules for `x`.  

## Workflow  
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. Check if `training` is true. If yes, ensure device `d` is on. If off, set it to on.  
3. Ensure device `c` is off. If on, set it to off.  

## Verification  
- Confirm device `d` is on, device `c` is off, and device `x` is off (via shared skill) in the final on-list.  
- No reward is earned for this action, as it corrects an initial incorrect state.  

## Constraints / Guardrails  
- Only applies when `training` and `breakout_groups` are true.  
- Does not affect other devices or attributes.  
- Assumes device x is part of the device catalog and the shared skill is available.  

## Output  
- Device `d` is on, device `c` is off, and device `x` is off, aligning with the policy for training with breakout groups.
