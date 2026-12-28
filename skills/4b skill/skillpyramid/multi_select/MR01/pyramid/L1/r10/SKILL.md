---
name: multi-select-mr01-r10
description: |
  **Skill Output**
---

The trajectory confirms that for a **training session** with **large_meeting** (true), **remote_attendees** (false), **breakout_groups** (true), and **presentation** (false), the required devices are **a (Main lighting)**, **b (Door occupancy sign)**, and **e (Lectern amplification)**.  

# Multi-Select MR01-R10

## Purpose
A concrete application of device selection logic using attribute-based rules and venue-fixed policies to determine required devices for a booking.

## When to Use
- When applying device selection logic to a specific booking scenario
- When resolving device requirements based on attributes and venue policies
- When validating device selections against attribute rules and policy constraints

## Inputs / Expected Context
- Booking attributes (training, remote_attendees, breakout_groups, large_meeting, presentation)
- Venue-fixed device policies
- Attribute-specific device rules

## Workflow
[reuse skill: device-selection-logic | when: booking attributes and policies are known | provides: validated device list]  
1. Delegate device selection to the reusable framework for attribute-based rules and policies.  
2. Validate the output against attribute requirements and policy constraints.  
3. Confirm the final device list matches the expected requirements (a, b, e).  

## Verification
- Confirm the output includes only required devices (a, b, e).  
- Ensure no unnecessary devices (c, f, d, x, y) are included.  
- Verify alignment with venue-fixed policies for always-on devices (a, b).  

## Constraints / Guardrails
- Reuse the device-selection-logic skill for consistent device determination.  
- Ensure the framework's rules take precedence over policy defaults when conflicts arise.  
- Do not assume devices are required unless explicitly validated by the framework.  

## Output
A validated list of required devices: **a (Main lighting)**, **b (Door occupancy sign)**, and **e (Lectern amplification)**.
