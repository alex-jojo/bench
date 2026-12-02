---
name: device-setup-policy-based-on-booking-attributes
description: |
  High-level policy for mapping booking attributes to device states
---

# Device Setup Policy Based on Booking Attributes  

## Purpose  
A high-level guide for configuring room devices based on booking attributes like training, breakout groups, large meetings, presentation, and remote attendees.  

## When to Use  
When booking attributes (training, breakout_groups, large_meeting, presentation, remote_attendees) dictate device states.  

## Inputs / Expected Context  
- Booking attributes (training, breakout_groups, large_meeting, presentation, remote_attendees)  
- Device catalog IDs and initial states  

## Workflow  
1. Map each attribute to required device states (e.g., training → devices a, b; breakout_groups → devices d, x).  
2. Apply policy rules: devices are on if required by ≥2 attributes, off if required by none.  
3. Adjust devices sequentially, verifying state changes.  
4. Call `ready()` when all required devices are on and others are off.  

## Verification  
- Final on-list matches expected device states derived from attributes.  
- No conflicting device states (e.g., a device required by two attributes is on).  

## Constraints / Guardrails  
- Devices are governed by at most two attributes.  
- Initial device states may be overridden by policy.  
- Policy prioritizes attribute-based rules over initial states.  

## Output  
A device configuration that aligns with the booking attributes, ensuring all required devices are on and others are off.
