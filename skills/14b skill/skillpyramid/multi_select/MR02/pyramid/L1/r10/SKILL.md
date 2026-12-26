---
name: multi-select-mr02-r10
description: |
  Provisional Skill for Instance R10 with Reuse
---

# Provisional Skill for Instance R10 with Reuse

## Purpose  
Delegate device enablement for breakout_groups and large_meeting attributes to the shared skill, while retaining task-specific logic for main lighting.

## When to Use  
When `breakout_groups` is true (requires main lighting and door occupancy sign) and `large_meeting` is true (requires door occupancy sign), but no other attributes (e.g., training, presentation) apply.

## Inputs / Expected Context  
- Task attributes: `breakout_groups`, `large_meeting`  
- Task-specific context: No training, no presentation, small group, in-person  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: breakout_groups is true | provides: enable device f (shared whiteboard link)]  
2. [reuse skill: enable-device-when-attribute | when: large_meeting is true | provides: enable device b (door occupancy sign)]  
3. Enable device a (main lighting) explicitly when `breakout_groups` is true (not covered by shared skill).  

## Verification  
- Confirm that:  
  - Device f is enabled ⇔ `breakout_groups` is true.  
  - Device b is enabled ⇔ `large_meeting` is true.  
  - Device a is enabled ⇔ `breakout_groups` is true.  
- Ensure no extra devices (e.g., e, x) are included.  

## Constraints / Guardrails  
- This skill explicitly enables device a (main lighting) for `breakout_groups` scenarios, which is not covered by the shared skill.  
- The shared skill does not handle device a enablement, so it is retained here.  

## Output  
A list of enabled devices:  
- `a` (main lighting) when `breakout_groups` is true  
- `b` (door occupancy sign) when `large_meeting` is true  
- `f` (shared whiteboard link) when `breakout_groups` is true
