---
name: multi-select-mr02-r14
description: |
  Provisional Skill for Instance R14 with shared device enablement logic
---

# Provisional Skill for Instance R14  

## Purpose  
Handle device enablement for scenarios with `large_meeting = true`, `remote_attendees = true`, and `breakout_groups = true`, while delegating attribute-based device activation to a shared capability.  

## When to Use  
When a meeting has:  
- `large_meeting = true`  
- `remote_attendees = true`  
- `breakout_groups = true`  
- `presentation = false`  

## Inputs / Expected Context  
- Task attributes: `remote_attendees`, `large_meeting`, `breakout_groups`, `presentation`  
- Device catalog (IDs a–y)  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: attributes match | provides: device enablement for d, c, b, f]  
2. Enable devices `a` (Main lighting) and `e` (Lectern amplification) as baseline requirements (unresolved dependency).  

## Verification  
- Confirm devices `d`, `b`, and `f` are enabled via the shared skill (matches `remote_attendees`, `large_meeting`, `breakout_groups`).  
- Confirm device `c` remains disabled due to `presentation = false` (shared logic).  
- Confirm devices `a` and `e` are enabled regardless of attributes (baseline requirement).  

## Constraints / Guardrails  
- Does not consider `training` or `presentation` for device enablement beyond shared logic.  
- Baseline devices `a` and `e` are enabled unconditionally (unverified policy).  

## Output  
Enabled devices: `d`, `b`, `f` (via shared logic), `a`, `e` (baseline).
