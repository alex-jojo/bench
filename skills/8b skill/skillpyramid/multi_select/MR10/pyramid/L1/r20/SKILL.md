---
name: multi-select-mr10-r20
description: |
  Skill: Device State Adjustment for Remote Attendees with Shared Configuration
---

### Skill: Device State Adjustment for Remote Attendees with Shared Configuration  
**Supported Rule**: When `remote_attendees` is true, devices `x` and `y` should be turned off. Additionally, when `training` and `breakout_groups` are true, reuse the shared configuration to ensure devices `a` and `b` are on and device `y` is off.  
**Applicability**: This rule applies to the current booking attributes (`remote_attendees: true`) and aligns with the observed outcome where `x` and `y` were disabled to achieve a successful setup.  

**Evidence**:  
- In trajectory `R20`, `remote_attendees: true` coincided with the explicit disabling of `x` and `y` (steps 2–3), which contributed to the final successful state (`task_success: true`).  
- The initial state included `x` and `y` as on, but they were toggled off, suggesting a policy preference for their deactivation under remote attendance.  

**Unresolved Alternatives**:  
- **Alternative 1**: The disabling of `x` and `y` might relate to `breakout_groups: true` rather than `remote_attendees`. However, no other trajectory with `breakout_groups: true` and `remote_attendees: true` is provided to confirm this.  
- **Alternative 2**: The policy could depend on `training: true`, but no direct link between `training` and `x/y` states is evident in the data.  

**Exclusion**:  
- The evidence rules out the possibility that `x` and `y` were left on in this case (they were explicitly turned off).  
- No other device state changes (e.g., `a`, `b`, `d`, `f`) contradict the rule, as they were left on in the final state.  

**Limitation**: This rule is derived from a single instance and cannot be generalized as an "always" or "never" rule without further validation.  

## Workflow  
1. [reuse skill: activate-a-b-deactivate-y | when: training and breakout_groups are true | provides: turn on a and b, turn off y]  
2. If `remote_attendees` is true:  
   - Turn off device `x` if it is on  
   - Turn off device `y` if it is on  

## Verification  
- Confirm `x` and `y` are off when `remote_attendees` is true  
- Confirm `a` and `b` are on and `y` is off when `training` and `breakout_groups` are true  

## Constraints / Guardrails  
- Only applies when `remote_attendees` is true  
- Does not modify other devices (e.g., `a`, `b`, `d`, `f`) unless explicitly required by the shared configuration  
- Preserves existing rules for other attribute combinations
