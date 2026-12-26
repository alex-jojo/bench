---
name: multi-select-mr06-r17
description: |
  Provisional Skill for Instance R17 with atomic device enablement delegation
---

# Provisional Skill for Instance R17

## Purpose  
Delegate device enablement for large meetings with remote attendees and training sessions using atomic attribute-based rules.

## When to Use  
Triggered when `large_meeting`, `remote_attendees`, and `training` are all true in the booking request.

## Inputs / Expected Context  
- Booking attributes: `large_meeting`, `remote_attendees`, `training`  
- Current device state (all devices start off)  

## Workflow  
1. [reuse skill: device-enablement-attributes | when: `large_meeting`, `remote_attendees`, `training` | provides: atomic device enablement based on attributes]  
2. Confirm the on-list contains exactly `d`, `e`, `a`, `b` as required by the shared rule set.  

## Verification  
- Verify the shared skill's output matches the expected device set (`d`, `e`, `a`, `b`) under the given attributes.  
- Ensure no extraneous devices are enabled beyond those specified by the shared rules.  

## Constraints / Guardrails  
- This skill assumes the shared atomic rule set correctly implements device enablement for the specified attributes.  
- Does not handle device disablement or untested scenarios (e.g., `a` for small meetings).  

## Output  
A complete on-list of enabled device IDs (`d`, `e`, `a`, `b`) derived from the shared rule set, ready for final confirmation.
