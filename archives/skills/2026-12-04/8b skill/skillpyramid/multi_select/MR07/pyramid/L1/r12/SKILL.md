---
name: multi-select-mr07-r12
description: |
  Skill: Device Setup Based on Presentation and Training Attributes with Breakout Group Support
---

### Skill: Device Setup Based on Presentation and Training Attributes with Breakout Group Support  
**Supported Rules**:  
- **Devices `a`, `b`, `c`, and `e` must be on** when `presentation` and `training` are true, regardless of other attributes.  
- **Devices `f` and `y` are off** in this configuration, indicating they are not required for the given attributes.  
- **Devices `a` and `b` must be on** when `breakout_groups` is true (reused from `enable-devices-a-b-breakout-groups`).  

**Applicability**:  
- This rule applies when `presentation` is true and `training` is true (as in this instance).  
- It overrides initial device states (e.g., `f` and `y` were initially on but were turned off).  

**Unresolved Alternatives**:  
- The policy might depend on additional attributes (e.g., `large_meeting` or `breakout_groups`), but the evidence here does not confirm or refute this.  
- The role of `remote_attendees` (false in this case) remains untested for device requirements.  

**Evidence**:  
- Trajectory **R12** shows `f` and `y` were turned off, aligning with the final target state of `a`, `b`, `c`, `e`.  
- The reward points (1 for each correct toggle) confirm these devices were critical to the setup.  
- No evidence rules out alternative configurations (e.g., `large_meeting` affecting device states), but this instance does not test those scenarios.  

**Caveat**:  
A single example cannot establish an absolute rule. This skill is valid for the recorded conditions but may require refinement with additional data.

## Workflow
1. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups is true | provides: ensures a and b are on]  
2. Check if `presentation` is true and `training` is true.  
3. If true, ensure devices `a`, `b`, `c`, and `e` are explicitly turned **on**.  
4. Ensure devices `f` and `y` are turned **off**.  
5. Leave all other devices unchanged unless specified by other rules.  

## Verification
- Confirm devices `a`, `b`, `c`, and `e` are in the `on` state after execution.  
- Confirm devices `f` and `y` are in the `off` state after execution.  
- No other devices should be altered unless required by separate rules.  

## Constraints / Guardrails
- This rule is **narrower** than broader skills (e.g., r01, r03, r04) and does not override their additional requirements.  
- Does not handle device states for other attributes like `training` or `large_meeting`.  
- The reuse of `enable-devices-a-b-breakout-groups` ensures compliance with the shared requirement for `breakout_groups`.  

## Output
- Devices `a`, `b`, `c`, and `e` are guaranteed to be **on** when `presentation` and `training` are true.  
- Devices `a` and `b` are guaranteed to be **on** when `breakout_groups` is true (via reuse).  
- Devices `f` and `y` are guaranteed to be **off** in this configuration.
