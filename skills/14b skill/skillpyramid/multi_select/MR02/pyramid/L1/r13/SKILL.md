---
name: multi-select-mr02-r13
description: |
  Training session setup with breakout groups and lighting requirements
---

# Training Session Setup with Breakout Groups and Lighting Requirements

## Purpose  
Configure room for training sessions with breakout groups, ensuring main lighting is always on and delegating attribute-based device enables to a shared skill.

## When to Use  
For training sessions requiring breakout groups and where:  
- Main lighting (a) is always required  
- Door occupancy sign (b) is needed for large meetings  
- Shared whiteboard link (f) is required for breakout groups  
- Video conferencing terminal (d) is needed for remote attendees  
- Projector (c) is required for presentations  

## Inputs / Expected Context  
- Task attributes: `remote_attendees`, `presentation`, `large_meeting`, `breakout_groups`  
- Fixed requirement: Main lighting (a) must be enabled regardless of attributes  

## Workflow  
1. **Enable main lighting (a)** as a fixed requirement for all training sessions.  
2. **[reuse skill: enable-device-when-attribute | when: attributes remote_attendees/presentation/large_meeting/breakout_groups are true | provides: enable d/c/b/f based on attributes]**  

## Verification  
- Confirm main lighting (a) is enabled.  
- Confirm devices d, c, b, f are enabled exactly when their corresponding attributes are true.  
- Ensure no extra devices are enabled beyond these rules.  

## Constraints / Guardrails  
- Main lighting (a) is always required regardless of other attributes.  
- This skill does not handle training-specific logic beyond lighting and attribute-based devices.  
- The shared skill `enable-device-when-attribute` must be used for attribute-driven device enables.  

## Output  
A complete device configuration for training sessions with breakout groups, including:  
- Main lighting (a) always enabled  
- Attribute-specific devices (d, c, b, f) enabled conditionally based on task attributes.
