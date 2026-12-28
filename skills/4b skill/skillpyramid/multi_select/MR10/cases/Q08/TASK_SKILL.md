# Setup Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for large meetings, ensuring exactly the required devices are enabled based on venue policy and attribute interactions.

## Possible Strategies
1. **Identify core requirements** for large meetings (e.g., main lighting, door occupancy sign).  
2. **Check for fixed policies** that may require devices regardless of attributes.  
3. **Exclude devices** not tied to active attributes (e.g., breakout groups, remote attendees).  
4. **Confirm readiness** after enabling required devices.

## Retrieved Lessons
- **Large meetings** typically require **main lighting (a)** and **door occupancy sign (b)** for visibility and status indication.  
- **Video conferencing terminal (d)** may be required for training or breakout groups, but is unnecessary here (training = false, breakout_groups = false).  
- **Projector (c)** and **whiteboard link (f)** are excluded due to no presentation or training needs.  
- **Fixed policies** may prioritize door signs for large events, even without explicit attributes.  

## Execution Checklist
1. **Enable main lighting (a)**: Required for large meetings and general visibility.  
2. **Enable door occupancy sign (b)**: Standard for large-group protocols.  
3. **Call ready()**: Confirm the on-list contains only required devices (a, b).  

## Cautions
- Do not assume devices are required based on attribute names (e.g., "door sign" may be a fixed policy, not tied to remote attendees).  
- Avoid enabling devices not explicitly tied to active attributes (e.g., breakout groups, remote attendees).  
- If the on-list includes extraneous devices (e.g., d, f), the booking fails.  

Current observations and environment feedback always override this skill.