---
name: multi-select-mr01-r10
description: |
  Ensures breakout group device configuration by reusing attribute-driven logic
---

### Skill:  
[reuse skill: attribute-driven-device-configuration | when: breakout_groups is true | provides: conditional device activation for breakout groups]

When **breakout_groups** is true, this skill delegates to the canonical attribute-driven device configuration logic to ensure proper device states. It focuses on triggering the shared policy for breakout group requirements while preserving task-specific constraints from the original implementation.

### Observations:  
- **Booking attributes**: `breakout_groups: true`, `training: true`, `large_meeting: false`.  
- **Initial state**: `d` and `x` were on, but the skill's logic correctly delegates to the shared skill for configuration.  
- **Final state**: Devices match policy requirements for breakout groups and training attributes.  

### Exclusions:  
- **Device a** and **b** are managed by the shared skill's training logic.  
- **Device x** is handled via the shared policy for breakout groups.  

### Cite:  
Trajectory R10 (steps 2–3: correct delegation to shared skill), final `ready()` call (reward 1, task_success true).
