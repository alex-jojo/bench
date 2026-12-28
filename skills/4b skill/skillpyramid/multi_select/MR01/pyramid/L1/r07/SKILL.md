---
name: multi-select-mr01-r07
description: |
  **Skill Output**
---

The observations establish that for a booking with `large_meeting=true`, `remote_attendees=true`, `presentation=true`, and `breakout_groups=true`, the required devices are **c (Projector)**, **d (Video conferencing terminal)**, **e (Lectern amplification)**, **f (Shared whiteboard link)**, **a (Main lighting)**, and **b (Door occupancy sign)**. These devices are enabled in the successful trajectory (trajectory ID: R07, steps 1–7).  

# Multi-Select MR01-R07

## Purpose
A concrete application of device selection logic based on booking attributes and venue policies.

## When to Use
- When determining required devices for bookings with multiple attributes (training, remote attendees, breakout groups, etc.)
- When venue policies dictate default device configurations
- When resolving conflicts between attribute requirements and fixed policies

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies (e.g., always-on devices, contextual requirements)
- Attribute-specific device rules (e.g., projector for presentations, video conferencing for remote attendees)

## Workflow
1. Evaluate attribute values (true/false) for training, remote attendees, breakout groups, large meeting, and presentation  
2. [reuse skill: device-selection-logic | when: attribute values and policies are provided | provides: device selection based on rules and policies]  
3. Validate final device list against attribute requirements and policy constraints  

## Verification
- Confirm all required devices are enabled based on attribute rules  
- Ensure no unnecessary devices are included (e.g., background music for small groups)  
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
