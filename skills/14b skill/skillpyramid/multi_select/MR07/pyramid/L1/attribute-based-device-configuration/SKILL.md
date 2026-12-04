---
name: attribute-based-device-configuration
description: |
  Configure room devices based on combinations of up to two booking attributes (e.g., breakout_groups + large_meeting, training + remote_attendees).
---

# Attribute-Based Device Configuration  

## Purpose  
Provide a high-level framework for determining device states (on/off) based on combinations of booking attributes, aligning with the policy that devices depend on at most two attributes.  

## When to Use  
When setting up the room for a booking with known attributes (e.g., breakout_groups, large_meeting, training, remote_attendees, presentation) to determine which devices should be activated or deactivated.  

## Inputs / Expected Context  
- Booking attributes (e.g., breakout_groups, large_meeting, training, remote_attendees, presentation).  
- Device catalog mapping attributes to specific devices (e.g., breakout_groups → device f, training + remote_attendees → devices a, b, c).  

## Workflow  
1. Identify the active booking attributes (e.g., breakout_groups: true, large_meeting: true).  
2. Determine applicable attribute pairs (e.g., breakout_groups + large_meeting, training + remote_attendees).  
3. Apply lower-level rules for each pair to set devices on/off (e.g., turn on devices a, b when training and remote_attendees are true).  
4. Verify that all required devices are on and excluded devices are off based on the attribute combinations.  

## Verification  
Confirm that the final device state matches the target derived from the active attribute pairs and their associated device rules (e.g., task_success: true after applying rules for breakout_groups + large_meeting).  

## Constraints / Guardrails  
- Only up to two attributes may influence a device’s state.  
- Device catalog is required to map attribute pairs to specific devices.  
- Conflicting rules from different attribute pairs must be resolved per the booking’s priority attributes (e.g., breakout_groups overrides training if both are active).  

## Output  
A validated room configuration where device states align with the booking’s attribute combinations, ensuring task_success: true.  

```text  
[reuse skill: multi-select-mr07-r01 | when: breakout_groups=true | provides: device f on]  
[reuse skill: multi-select-mr07-r02 | when: breakout_groups=true | provides: devices e,f on, a,x off]  
[reuse skill: multi-select-mr07-r03 | when: breakout_groups=true + large_meeting=true | provides: a,b on, e,y off]  
[reuse skill: multi-select-mr07-r04 | when: training=true + breakout_groups=true | provides: a,b on, y off]  
[reuse skill: multi-select-mr07-r05 | when: breakout_groups=true + remote_attendees=true | provides: d,e,f on, c off]  
[reuse skill: multi-select-mr07-r06 | when: breakout_groups=true | provides: x off]  
[reuse skill: multi-select-mr07-r07 | when: presentation=true + remote_attendees=true + training=true | provides: a,b,c on, f,y off]  
[reuse skill: multi-select-mr07-r08 | when: training=true | provides: a,b on; breakout_groups=false → f off]  
[reuse skill: multi-select-mr07-r09 | when: presentation=true + large_meeting=true | provides: a,b,c,e on, d,x off]  
[reuse skill: multi-select-mr07-r10 | when: remote_attendees=true + large_meeting=true | provides: x on]  
[reuse skill: multi-select-mr07-r11 | when: remote_attendees=true + training=true | provides: b,d,e on, f,y off]  
[reuse skill: multi-select-mr07-r12 | when: presentation=true + training=true | provides: a,b,c,e on, f,y off]  
[reuse skill: multi-select-mr07-r13 | when: training=true + breakout_groups=true | provides: b,c,e,f on, d,y off]  
[reuse skill: multi-select-mr07-r14 | when: breakout_groups=true + presentation=true + remote_attendees=true + large_meeting=true | provides: c,e,f on, y off]  
[reuse skill: multi-select-mr07-r15 | when: presentation=true + remote_attendees=true + training=true + large_meeting=true | provides: a,b,c,d,e,f on, x off]  
[reuse skill: multi-select-mr07-r16 | when: presentation=true + remote_attendees=true | provides: a,b,c,d on, f,x off]  
[reuse skill: multi-select-mr07-r17 | when: presentation=true + remote_attendees=true + large_meeting=true | provides: a,b,c,d,e on]  
[reuse skill: multi-select-mr07-r18 | when: presentation=true + large_meeting=true + breakout_groups=true | provides: a,f on, d,b,c,e off]  
[reuse skill: multi-select-mr07-r19 | when: training=true + breakout_groups=true | provides: a,e on, d,y off]  
[reuse skill: multi-select-mr07-r20 | when: presentation=true + training=true + breakout_groups=true + remote_attendees=true | provides: a,c,e on, x,y off]  
```
