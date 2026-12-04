---
name: device-configuration-booking-attributes
description: |
  Abstract pattern for configuring devices based on combinations of booking attributes (e.g., breakout_groups, remote_attendees, training, large_meeting, presentation) according to policy rules derived from historical trajectories.
---

# Device Configuration Based on Booking Attributes  

## Purpose  
Determine device activation/deactivation states by evaluating combinations of booking attributes (e.g., breakout_groups, remote_attendees, training, large_meeting, presentation) against a fixed policy that maps attribute conditions to device states.  

## When to Use  
When setting up the room for a booking with specific attribute combinations (e.g., breakout_groups = true, training = true) that require device states to align with predefined rules derived from historical data.  

## Inputs / Expected Context  
- Booking attributes (e.g., breakout_groups, remote_attendees, training, large_meeting, presentation)  
- Device catalog identifying switches (e.g., a, b, c, d, e, f, x, y)  
- Current room state (initial on-list)  

## Workflow  
1. **Evaluate attribute combinations** (e.g., breakout_groups + training, remote_attendees + large_meeting).  
2. **Apply attribute-specific rules** from lower-level skills (e.g., "turn on f when breakout_groups is true").  
3. **Iteratively adjust device states** using set_device() based on attribute-driven conditions.  
4. **Confirm readiness** with ready() only when all required devices are on and others are off, as dictated by the policy.  

## Verification  
- All devices required by the policy for the current attribute combination must be on.  
- All devices excluded by the policy must be off.  
- The final on-list must match the target state derived from attribute rules.  

## Constraints / Guardrails  
- Device states are determined by **up to two attributes** at a time (e.g., training + breakout_groups).  
- The policy is **fixed** and does not allow dynamic overrides.  
- Each device’s state must be explicitly validated against attribute rules.  

## Output  
A room configuration where device states strictly adhere to the policy derived from the booking’s attribute combination, ensuring task_success = true.
