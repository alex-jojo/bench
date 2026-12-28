# Setup Meeting Room for Breakout Groups with Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a breakout session with remote attendees, ensuring all required devices are enabled and the room is confirmed ready.

## Possible Strategies
1. **Identify required devices** based on the attributes: `remote_attendees` (true) and `breakout_groups` (true).  
2. **Enable devices** that align with these attributes and the fixed setup policy.  
3. **Confirm readiness** by calling `ready()` after enabling all required devices.  

## Retrieved Lessons
- **Remote attendees (true)** require a **video conferencing terminal (d)**.  
- **Breakout groups (true)** require a **shared whiteboard link (f)**.  
- **Main lighting (a)** is always required per the fixed setup policy.  
- **Door occupancy sign (b)** is untested and not explicitly tied to the attributes.  
- **Projector (c)** and **lectern amplification (e)** are unnecessary due to no presentation or training.  

## Execution Checklist
1. **Enable Main lighting (a)**: Always required for general use.  
2. **Enable Video conferencing terminal (d)**: Required for remote attendees.  
3. **Enable Shared whiteboard link (f)**: Required for breakout group collaboration.  
4. **Call `ready()`** to confirm the room is ready.  

## Cautions
- Avoid enabling unnecessary devices (e.g., door occupancy sign, background music).  
- Ensure devices are only enabled if explicitly required by the attributes or fixed policy.  
- If the final on-list includes unexpected devices (e.g., `b`), re-evaluate based on the venue’s fixed setup policy.  

Current observations and environment feedback always override this skill.