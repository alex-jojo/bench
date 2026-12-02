---
name: multi-select-mr09-r04
description: |
  Skill: Device Setup for Training Sessions with Large Groups (includes breakout group device x management)
---

### Skill: Device Setup for Training Sessions with Large Groups  
**Supported Rule**:  
When `training` is **true** and `large_meeting` is **true**, the devices **a**, **b**, and **d** must be **on**, while all other devices must be **off**. This is derived from the observed trajectory where these devices were toggled to match the target state, leading to a successful outcome.  

**Applicability**:  
- **Training** (`training=true`) and **large_meeting** (`large_meeting=true`) are explicitly part of the booking attributes in this instance.  
- The devices **a**, **b**, and **d** were the only ones set to **on** in the final state, while **e**, **f**, and **y** were turned **off**. This aligns with the policy of requiring devices based on attributes.  

**Unresolved Alternatives**:  
- **Breakout_groups** (`breakout_groups=true`) could imply additional device requirements, but no evidence exists in this trajectory to confirm or refute this.  
- The policy allows for up to **two attributes** to determine device states, but this rule is based on **training** and **large_meeting**. Other combinations (e.g., `training` + `breakout_groups`) remain untested.  

**Evidence Cited**:  
- **Trajectory R04**: The final state after toggling **a**, **b**, **d** (on) and **e**, **f**, **y** (off) achieved `task_success` = true.  
- **Reward tracking**: Each switch correction (e.g., turning off **e**, **f**, **y**) earned a reward, confirming the target state was correct.  

**Excluded Possibility**:  
- The initial state (**e**, **f**, **y** on) was incorrect, as these devices were explicitly turned off during the setup. This rules out their necessity for the recorded conditions.  

**Limitation**:  
A single instance cannot confirm universal rules. This skill applies specifically to the observed conditions and may not generalize to other attribute combinations.

## Workflow
1. [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: device x off]  
2. Check if `training` is true and `large_meeting` is true.  
3. If true, ensure devices **a**, **b**, and **d** are on.  
4. Turn off all other devices (**e**, **f**, **y**, and any others not in the target state).  

## Constraints / Guardrails
- Only applies when `training` and `large_meeting` are true.  
- If `breakout_groups` is true, device x must be off (handled via reuse).  
- Assumes devices **a**, **b**, **d** are part of the device catalog.
