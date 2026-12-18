---
name: multi-select-mr03-r13
description: |
  Skill: Training with Breakout Groups Requires Video Conferencing, Lighting, Door Sign, and Whiteboard
---

### Skill: Training with Breakout Groups Requires Video Conferencing, Lighting, Door Sign, and Whiteboard  
**Applicability**: When `training = true` and `breakout_groups = true`, the required devices are determined by the attribute-specific device rules.

**Evidence**:  
- The trajectory enabled devices and succeeded (task_success: true).  
- The initial conditions matched `training = true`, `breakout_groups = true`, and `remote_attendees = false`.  
- **Device f** (Shared whiteboard link) aligns with breakout groups needing collaborative tools.  
- **Device a** (Main lighting) and **b** (Door occupancy sign) are likely standard for training setups.  

**Unresolved Alternatives**:  
- **Device d**’s necessity for non-remote training sessions is untested.  
- **Device b** might be required for all meetings, not just training.  

**Excluded Possibilities**:  
- **Device c**, **e**, **x**, and **y** were not enabled, ruling out their necessity for this configuration.  

**Limitation**: This rule applies to this specific instance and cannot generalize to all scenarios (e.g., large meetings or presentations).

[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: training = true and breakout_groups = true | provides: device requirements based on attributes]

## Workflow
1. **Trigger**: When `training = true` and `breakout_groups = true`, invoke the attribute-specific device rules.  
2. **Execution**: The shared rule set enables devices based on `training` and `breakout_groups` attributes.  

## Verification
- Confirm devices are enabled according to the shared rule set.  
- Validate that no unnecessary devices are included.  

## Constraints / Guardrails
- Relies on the shared rule set for device logic.  
- Assumes the shared skill correctly handles attribute-specific conditions.
