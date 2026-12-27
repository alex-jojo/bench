---
name: device-assignment-by-attributes
description: |
  Maps booking attributes to required devices using fixed policies and conditional rules
---

# Device Assignment Based on Booking Attributes  

## Purpose  
Abstracts the compositional logic of determining device requirements through attribute-based decision-making, applying fixed setup policies and attribute-specific rules.  

## When to Use  
- Training sessions  
- Presentations  
- Remote attendees  
- Large meetings  
- Breakout groups  

## Inputs / Expected Context  
- `training` (boolean)  
- `presentation` (boolean)  
- `remote_attendees` (boolean)  
- `large_meeting` (boolean)  
- `breakout_groups` (boolean)  

## Workflow  
1. **Fixed Setup Policy**: Always enable `b (Door occupancy sign)`.  
2. **Attribute-Specific Rules**:  
   - `training → e (Lectern amplification)`  
   - `presentation → c (Projector)`  
   - `remote_attendees → d (Video conferencing terminal)`  
   - `large_meeting → a (Main lighting)`  
   - `breakout_groups → f (Shared whiteboard link)`  
3. **Exclude Unnecessary Devices**:  
   - `x (Background music)`, `y (Decorative lights)` unless explicitly required.  

## Verification  
- Final on-list contains exactly the required devices (no extras or misses).  
- Fixed devices (`b`) are always enabled.  
- Attribute-driven devices match the booking facts.  

## Constraints / Guardrails  
- Fixed policies override attribute-based decisions when conflicting.  
- Unmentioned attributes (e.g., `training = false`) exclude device requirements.  
- Trajectory failures indicate extra devices (e.g., `b`, `d`, `y`) are not required.  

## Output  
A complete list of required devices based on the booking attributes and venue policies.
