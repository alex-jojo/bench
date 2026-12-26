---
name: multi-select-mr06-r09
description: |
  Provisional Skill for Instance R09 with atomic device enablement delegation
---

# Provisional Skill for Instance R09

## Purpose  
Delegate device enablement to a shared atomic skill while enforcing scenario-specific constraints  

## When to Use  
Triggered when:  
- `presentation` is true  
- `remote_attendees` is true  
- `training` is false  
- `large_meeting` is false  
- `breakout_groups` is false  

## Inputs / Expected Context  
- Booking attributes matching the above conditions  
- [reuse skill: device-enablement-attributes | when: attribute triggers | provides: device enablement logic]  

## Workflow  
1. Reuse device-enablement-attributes to handle core device enablement logic  
2. Verify that only devices `d` (Video conferencing terminal) and `c` (Projector) are enabled  
3. Confirm no other devices (`a`, `b`, `e`, `f`) are enabled due to attribute constraints  

## Verification  
- Check on-list contains exactly `c` and `d`  
- Ensure `a`, `b`, `e`, and `f` are not enabled  
- Validate attribute conditions match the scenario's constraints  

## Constraints / Guardrails  
- Only applies to scenarios with `presentation` and `remote_attendees` true  
- Explicitly excludes `training`, `large_meeting`, and `breakout_groups` attributes  
- Does not handle untested edge cases beyond defined constraints  

## Output  
A confirmed on-list containing only `c` (Projector) and `d` (Video conferencing terminal) as required by the scenario's attribute conditions
