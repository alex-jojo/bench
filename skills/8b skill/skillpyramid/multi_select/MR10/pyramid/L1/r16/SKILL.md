---
name: multi-select-mr10-r16
description: |
  Configure devices for presentation and remote attendees, with optional training breakout group settings
---

## Purpose
Configure devices for presentation and remote attendees, with optional training breakout group settings.

## When to Use
- `presentation` is true  
- `remote_attendees` is true  

## Inputs / Expected Context
- Booking attributes: `presentation: true`, `remote_attendees: true`  
- Initial device states may vary  

## Workflow
1. Turn on device **a** if it is off  
2. Turn on device **b** if it is off  
3. Turn on device **c** if it is off  
4. Turn on device **d** if it is off  
5. Turn off device **f** if it is on  
6. Turn off device **x** if it is on  
7. [reuse skill: activate-a-b-deactivate-y | when: training is true and breakout_groups is true | provides: a and b on, y off]

## Verification
- Confirm `a`, `b`, `c`, and `d` are on  
- Confirm `f` and `x` are off  
- If `training` and `breakout_groups` are true, confirm `y` is off  

## Constraints / Guardrails
- Only applies when both `presentation` and `remote_attendees` are true  
- Preserves existing rules for other attribute combinations  
- Does not modify devices outside of `a`, `b`, `c`, `d`, `f`, `x`, and `y` unless explicitly required  

## Output
- Devices `a`, `b`, `c`, and `d` are on  
- Devices `f` and `x` are off  
- If `training` and `breakout_groups` are true, device `y` is off
