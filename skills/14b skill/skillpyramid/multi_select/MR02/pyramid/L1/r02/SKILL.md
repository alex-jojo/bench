---
name: multi-select-mr02-r02
description: |
  Provisional Skill for Instance R02 with Reuse
---

# Provisional Skill for Instance R02

## Purpose
Delegate attribute-driven device enables to a shared rule while retaining context-specific device enables not covered by standard attributes.

## When to Use
When handling a meeting with attributes:  
- `remote_attendees = true`  
- `breakout_groups = true`  
- `training = true`  
- `presentation = false`  
- `large_meeting = false`

## Inputs / Expected Context
- Task attributes: `remote_attendees`, `breakout_groups`, `training`, `presentation`, `large_meeting`  
- Contextual note: `main lighting (a)` and `door occupancy sign (b)` were enabled in this case but their inclusion depends on venue-specific policies or untested conditions.

## Workflow
1. [reuse skill: enable-device-when-attribute | when: `remote_attendees` or `breakout_groups` are true | provides: device enables for d/f]  
2. Retain original logic: Enable `a (main lighting)` and `b (door occupancy sign)` as observed in this case, though their necessity depends on venue-specific policies or untested attributes.  

## Verification
- Confirm devices `d` and `f` are enabled via the shared rule.  
- Verify `a` and `b` are enabled as per this instance’s context, but note their inclusion requires validation against venue policies.  
- Ensure devices `c`, `e`, `x`, `y` are not enabled (as they were not required in this scenario).

## Constraints / Guardrails
- This skill does not assume `a` and `b` are universally required. Their inclusion depends on venue-specific policies or untested attributes.  
- The shared rule `enable-device-when-attribute` must be used for `d` and `f` enables.  
- `a` and `b` are not governed by the shared rule and may require additional testing for other attribute combinations.

## Output
A list containing:  
- `d` (video conferencing terminal) for `remote_attendees = true`  
- `f` (shared whiteboard link) for `breakout_groups = true`  
- `a` and `b` as observed in this case (subject to venue-specific validation).
