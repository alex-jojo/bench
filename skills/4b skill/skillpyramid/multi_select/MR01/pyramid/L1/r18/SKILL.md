---
name: multi-select-mr01-r18
description: |
  Determines required devices for bookings by applying attribute-based rules and venue-fixed policies through reusable logic
---

# Multi-Select MR01-R18  

## Purpose  
Uses device-selection-logic to determine required devices based on booking attributes and venue policies.  

## When to Use  
- When selecting devices for training sessions with specific attributes  
- When venue policies dictate default device configurations  
- When resolving conflicts between attribute requirements and fixed policies  

## Inputs / Expected Context  
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)  
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)  
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)  

## Workflow  
1. [reuse skill: device-selection-logic | when: attributes and policies are evaluated | provides: device selection via attribute-based rules and venue policies]  
2. Validate final device list against attribute requirements and policy constraints  
3. Ensure no unnecessary devices are included (e.g., background music for small groups)  
4. Confirm alignment with venue-fixed policies for always-on devices  

## Verification  
- Confirm all required devices are enabled based on attribute rules  
- Ensure no unnecessary devices are included  
- Verify alignment with venue-fixed policies for always-on devices  
- Check that attribute-specific rules are correctly applied  

## Constraints / Guardrails  
- Do not assume devices are required unless proven by attributes or policies  
- Avoid including devices not explicitly required by attributes  
- Respect venue-fixed policies for always-on devices  
- Resolve conflicts by prioritizing attribute rules over fixed policies when applicable  

## Output  
A validated list of required devices that:  
- Matches attribute-specific rules  
- Aligns with venue-fixed policies  
- Contains no unnecessary devices  
- Reflects the correct balance between attribute requirements and policy defaults
