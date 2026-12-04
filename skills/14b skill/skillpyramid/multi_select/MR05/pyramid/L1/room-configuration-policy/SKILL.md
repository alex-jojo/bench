---
name: room-configuration-policy
description: |
  Abstract schema for room setup based on attribute-driven device state rules
---

### Room Configuration Policy  

**Purpose**  
Define a hierarchical framework where device states are determined by evaluating combinations of booking attributes (e.g., breakout_groups, training, presentation) and applying attribute-specific device on/off configurations.  

**When to Use**  
Apply this schema when configuring room devices for meetings, trainings, or presentations, based on the organizer's specified attributes.  

**Inputs / Expected Context**  
- Booking attributes: breakout_groups, training, presentation, remote_attendees, large_meeting  
- Device catalog with identifiers (e.g., a, b, c, d, x, y)  

**Workflow**  
1. Evaluate the booking attributes to identify active conditions (e.g., breakout_groups=true, training=true).  
2. For each active condition, apply the corresponding device configuration rules derived from localized skills (e.g., turn on devices a and b for breakout_groups=true).  
3. Combine attribute-specific rules to determine the final device state (on/off) for each device.  
4. Ensure all required devices are on and non-required devices are off, then call `ready()` to confirm the setup.  

**Verification**  
- Confirm that all device states align with the booking attributes using localized rules.  
- Validate that `ready()` is called only when the target state matches the policy.  

**Constraints / Guardrails**  
- Rules are provisional and may require refinement based on additional data.  
- Conflicting attribute combinations (e.g., breakout_groups=true and remote_attendees=true) may require prioritization or further testing.  
- A single episode cannot confirm universal rules; policies must be validated across multiple bookings.  

**Output**  
A reusable room setup framework that dynamically configures devices based on attribute-triggered rules, enabling consistent and scalable room preparation for diverse meeting scenarios.
