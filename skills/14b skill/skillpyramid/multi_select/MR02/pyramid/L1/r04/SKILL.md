---
name: multi-select-mr02-r04
description: |
  Provisional Skill for Instance R04 with device enablement delegation
---

# Provisional Skill for Instance R04

## Purpose  
Handle training sessions with presentation, remote attendees, and large meeting attributes by delegating device enablement to a shared rule and managing task-specific requirements.

## When to Use  
For training sessions where:  
- `presentation: true`  
- `remote_attendees: true`  
- `large_meeting: true`  

## Inputs / Expected Context  
- Task attributes: `presentation`, `remote_attendees`, `large_meeting`, `training`  
- Device catalog: a (Main lighting), b (Door occupancy sign), c (Projector), d (Video conferencing terminal), e (Lectern amplification)  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: attribute conditions met | provides: device enablement for d, c, b, f]  
2. If `training: true`, enable device e (Lectern amplification)  
3. If `presentation: true`, ensure device a (Main lighting) is enabled  

## Verification  
- Confirm devices d, c, b, and f are enabled per attribute conditions via the shared skill  
- Verify device e is enabled when `training: true`  
- Confirm device a is enabled when `presentation: true`  

## Constraints / Guardrails  
- Delegates only device enablement for d, c, b, f to the shared skill  
- Retains responsibility for training-specific device e and presentation-specific device a  
- Does not generalize to other attribute combinations  

## Output  
A complete set of enabled devices including:  
- d (video conferencing terminal) if `remote_attendees: true`  
- c (projector) if `presentation: true`  
- b (door occupancy sign) if `large_meeting: true`  
- e (lectern amplification) if `training: true`  
- a (main lighting) if `presentation: true`
