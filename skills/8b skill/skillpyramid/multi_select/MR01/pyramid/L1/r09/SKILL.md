---
name: multi-select-mr01-r09
description: |
  Skill: Large Meeting Setup Rule with attribute-driven device configuration
---

### Skill: Large Meeting Setup Rule  
**Supported Rule**: When `large_meeting` is true, apply attribute-driven device configuration for large meetings.  

**Evidence**:  
- In **R09**, `large_meeting` was true, and the final on-list included `a`, `b`, `c`, and `e` (devices `d` and `x` were turned off).  
- The policy requires evaluating devices based on attributes, and this episode aligns with the pattern of turning on `a`, `c`, and `e` for large meetings.  
- Device `b` was left on from the initial state, suggesting it is always required.  

**Excluded Possibilities**:  
- Device `d` and `x` were explicitly turned off, ruling out their necessity for this configuration.  
- `training` and `remote_attendees` were false, so their associated devices (if any) are not triggered here.  

**Unresolved Alternatives**:  
- Device `e`’s purpose is not explicitly tied to `large_meeting` in the policy, but its activation in this case supports the rule.  
- Other attributes (e.g., `presentation`) may influence device states in different scenarios, but this episode does not clarify their exact mappings.  

**Applicability**: This rule applies when `large_meeting` is true and `breakout_groups` is false. If `breakout_groups` were true, additional devices might be required, but this case does not test that.

## Workflow  
1. Check if `large_meeting` is true.  
2. [reuse skill: attribute-driven-device-configuration | when: large_meeting is true | provides: attribute-driven device configuration]  
3. Ensure no conflicting rules from overlapping attributes (e.g., `breakout_groups` vs. `training`).  

## Verification  
- Confirm device states match policy rules for active attributes.  
- Ensure no conflicting rules from overlapping attributes.  

## Constraints / Guardrails  
- Requires explicit `large_meeting` condition to trigger changes.  
- Cannot resolve conflicts between attributes (e.g., `breakout_groups` vs. `training`).  
- Preserves task-specific logic for large_meeting scenarios.
