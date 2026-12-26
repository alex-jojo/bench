---
name: multi-select-mr02-r12
description: |
  Provisional Skill for Instance R12 with attribute-based device delegation
---

# Provisional Skill for Instance R12

## Purpose  
Delegate device enablement for projector (c) and door occupancy sign (b) to shared attribute rules, while retaining specific rules for lectern amplification (e) and main lighting (a).

## When to Use  
When a meeting or training session has:  
- `presentation=true` (requires projector + lectern amplification)  
- `breakout_groups=true` and `large_meeting=true` (correlates with main lighting + door occupancy sign)  

## Inputs / Expected Context  
- Task attributes: `presentation`, `breakout_groups`, `large_meeting`  
- Device catalog: a (Main lighting), b (Door occupancy sign), c (Projector), e (Lectern amplification)  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: `presentation=true` | provides: enable projector (c)]  
2. If `presentation=true`, enable device e (Lectern amplification) separately.  
3. [reuse skill: enable-device-when-attribute | when: `large_meeting=true` | provides: enable door occupancy sign (b)]  
4. If `breakout_groups=true` and `large_meeting=true`, enable device a (Main lighting) based on contextual correlation.  

## Verification  
- Confirm projector (c) is enabled ⇔ `presentation=true` (via reuse).  
- Confirm door occupancy sign (b) is enabled ⇔ `large_meeting=true` (via reuse).  
- Verify lectern amplification (e) is enabled ⇔ `presentation=true` (local rule).  
- Verify main lighting (a) is enabled ⇔ `breakout_groups=true` and `large_meeting=true` (local rule).  

## Constraints / Guardrails  
- Does not consider `remote_attendees` or `breakout_groups` alone for device enablement.  
- Maintains local rules for e (Lectern amplification) and a (Main lighting) not covered by shared skill.  

## Output  
Enabled devices:  
- c (Projector) if `presentation=true`  
- e (Lectern amplification) if `presentation=true`  
- b (Door occupancy sign) if `large_meeting=true`  
- a (Main lighting) if `breakout_groups=true` and `large_meeting=true`
