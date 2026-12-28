# Setup Meeting for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a remote attendees scenario, enabling devices based on venue policy and attribute values.

## Possible Strategies
1. Identify devices required for remote attendees (video conferencing terminal).  
2. Include standard devices from the fixed setup policy (main lighting, door occupancy sign).  
3. Enable only devices explicitly required by attributes or policy.  

## Retrieved Lessons
- **Remote attendees (true)** → **Video conferencing terminal (d)** is required.  
- **Fixed setup policy** includes **Main lighting (a)** and **Door occupancy sign (b)** for all meetings.  
- **Presentation (false)** and **training (false)** exclude projector (c) and shared whiteboard link (f).  

## Execution Checklist
1. **Enable Main lighting (a)**: Standard for all meetings.  
2. **Enable Door occupancy sign (b)**: Fixed setup policy requirement.  
3. **Enable Video conferencing terminal (d)**: Required for remote attendees.  
4. Call `ready()` after enabling all required devices.  

## Cautions
- Only enable devices explicitly tied to attributes or policy.  
- Avoid unnecessary devices like projector (c) or background music (x) unless required.  
- Confirm the on-list contains exactly the required devices before calling `ready()`.  

Current observations and environment feedback always override this skill.