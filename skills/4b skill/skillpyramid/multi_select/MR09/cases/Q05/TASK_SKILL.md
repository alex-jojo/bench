# Setup Meeting for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for remote attendees by enabling required devices based on the venue's fixed setup policy and booking attributes.

## Possible Strategies
1. Identify devices required for remote attendees (video conferencing terminal).  
2. Enable main lighting as it is always required.  
3. Consider door occupancy sign for signaling room availability.  
4. Confirm the room is ready after enabling all required devices.  

## Retrieved Lessons
- **Remote attendees (true)**: Video conferencing terminal (d) is required.  
- **Main lighting (a)** is always required per policy.  
- **Door occupancy sign (b)** may be needed for signaling, though not explicitly mandated by attributes.  
- **Training (false)** and **no presentation (false)** rule out projectors (c), whiteboards (f), and decorative lights (y).  

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for any event.  
2. **Enable Video Conferencing Terminal (d)**: Mandatory for remote attendees.  
3. **Enable Door Occupancy Sign (b)**: Optional but likely needed for signaling.  
4. **Call `ready()`**: Confirm the room is ready after enabling all required devices.  

## Cautions
- Assume the venue's fixed policy, not everyday expectations.  
- Verify each device's necessity based on attributes, not just names.  
- Avoid enabling unnecessary devices (e.g., shared whiteboard link f, background music x).  
- If the on-list contains extra devices, the task fails.  

Current observations and environment feedback always override this skill.