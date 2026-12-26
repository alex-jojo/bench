---
name: meeting-attribute-based-device-configuration
description: |
  Enable devices based on meeting attributes while reusing main lighting activation
---

# Meeting Attribute-Based Device Configuration  

## Purpose  
Configure room devices conditionally based on meeting attributes (presentation, remote_attendees, breakout_groups, large_meeting, training) while delegating foundational lighting to a shared skill.  

## When to Use  
For any booking where device requirements depend on meeting attributes like presentations, remote participation, breakout groups, large groups, or training sessions.  

## Inputs / Expected Context  
- Meeting attributes: presentation, remote_attendees, breakout_groups, large_meeting, training  
- Reuse of [enable-main-lighting-on-room-ready] for foundational lighting  

## Workflow  
1. [reuse skill: enable-main-lighting-on-room-ready | when: room readiness | provides: main lighting (a)]  
2. Enable **c (Projector)** and **e (Lectern amplification)** if **presentation = true**  
3. Enable **d (Video conferencing terminal)** if **remote_attendees = true**  
4. Enable **f (Shared whiteboard link)** if **breakout_groups = true**  
5. Enable **b (Door occupancy sign)** if **large_meeting = true**  
6. Enable **e (Lectern amplification)** or **f (Shared whiteboard link)** if **training = true** (depending on context)  
7. Confirm the on-list contains all required devices before calling ready()  

## Verification  
- The on-list must include **a (Main lighting)** via reuse reference and all attribute-triggered devices (c, d, e, f, b) as appropriate  
- Device status confirms **a** is enabled through the shared skill  
- Task success requires exact match of required devices with no extras  

## Constraints / Guardrails  
- Main lighting activation is strictly delegated to [enable-main-lighting-on-room-ready]  
- Device inclusion must strictly follow attribute conditions to avoid task failure  
- No assumptions about device requirements outside explicitly defined attributes  

## Output  
A fully configured room with devices enabled according to meeting attributes and foundational lighting activated via shared skill.
