---
name: device-configuration-based-on-booking-attributes
description: |
  **Device Configuration Based on Booking Attributes**
---

# Device Configuration Based on Booking Attributes  

## Purpose  
A high-level skill for managing room device states based on booking attributes, ensuring devices are toggled on/off according to attribute intersections.  

## When to Use  
When booking attributes (training, presentation, large_meeting, breakout_groups, remote_attendees) dictate device states, and devices are required by at most two attributes.  

## Inputs / Expected Context  
- Booking attributes (training, presentation, large_meeting, breakout_groups, remote_attendees)  
- Device list with initial on/off states  
- Policy rules mapping attributes to device states  

## Workflow  
1. **Attribute Intersection**: Identify combinations of attributes (e.g., training + breakout_groups) that require specific devices.  
2. **Device Toggling**: For each attribute pair, toggle devices on/off based on policy rules.  
3. **Final Verification**: Confirm all devices in the final on-list align with the booking attributes.  

## Verification  
- All devices in the final on-list align with the booking attributes.  
- No device is required by more than two attributes.  
- Devices not tied to active attributes are explicitly off.  

## Constraints / Guardrails  
- Attributes may combine (e.g., training + large_meeting) to determine device states.  
- Devices are only required by at most two attributes.  
- Initial device states may differ from target states, but final states must match attributes.  

## Output  
A device configuration where devices are on/off based on the intersection of booking attributes, ensuring the room is ready for the booking.
