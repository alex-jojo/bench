# Device Selection for Training with Remote Attendees and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a training session with remote attendees and breakout groups, ensuring compliance with venue policies and attribute-based requirements.

## Possible Strategies
1. **Identify devices based on attributes**:  
   - **Large meeting (true)** → Main lighting (a), Door occupancy sign (b).  
   - **Remote attendees (true)** → Video conferencing terminal (d).  
   - **Breakout groups (true)** → Shared whiteboard link (f).  
2. **Apply fixed venue policies**: Always enable Main lighting (a) and Door occupancy sign (b) regardless of attributes.  
3. **Exclude unnecessary devices**: Avoid enabling devices not directly tied to the attributes (e.g., projector for presentation, background music).  

## Retrieved Lessons
- **Large meetings** require **a (Main lighting)** and **b (Door occupancy sign)**.  
- **Remote attendees** necessitate **d (Video conferencing terminal)**.  
- **Breakout groups** require **f (Shared whiteboard link)**.  
- **Training sessions** do not require devices unless tied to attributes (e.g., presentation).  

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings and fixed venue policy.  
2. **Enable Door occupancy sign (b)**: Required for large meetings and fixed venue policy.  
3. **Enable Video conferencing terminal (d)**: Required for remote attendees.  
4. **Enable Shared whiteboard link (f)**: Required for breakout groups.  
5. **Call `ready()`**: Confirm the on-list contains exactly **a, b, d, f**.  

## Cautions
- **Avoid unnecessary devices**: Do not enable projector (c) or lectern amplification (e) if presentation is false.  
- **Venue policies override intuition**: Always enable **a** and **b** regardless of attributes.  
- **Attribute conflicts**: If attributes conflict (e.g., training vs. presentation), prioritize explicit requirements.  

Current observations and environment feedback always override this skill.