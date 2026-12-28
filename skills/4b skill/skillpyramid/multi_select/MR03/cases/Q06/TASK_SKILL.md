# Setup Meeting Room for Breakout Groups with Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a breakout group session with remote attendees by enabling required devices based on the venue's fixed policy and the booking's attributes.

## Possible Strategies
1. Identify devices required for remote_attendees (video conferencing terminal) and breakout_groups (shared whiteboard link).  
2. Enable devices aligned with the venue's fixed policy for general room usability (main lighting, door occupancy sign).  
3. Confirm room readiness after enabling all required devices.  

## Retrieved Lessons
- **Remote attendees (true)** require **d (Video conferencing terminal)** for real-time communication.  
- **Breakout groups (true)** necessitate **f (Shared whiteboard link)** for collaboration across groups.  
- **Main lighting (a)** and **door occupancy sign (b)** are universally required for any event, per the venue's fixed policy.  
- **Projector (c)** and **lectern amplification (e)** are not required here, as **presentation is false** and **training is false**.  

## Execution Checklist
1. **Enable main lighting (a)**: Required for general room usability.  
2. **Enable door occupancy sign (b)**: Part of the venue's fixed policy for any meeting.  
3. **Enable video conferencing terminal (d)**: Necessary for remote attendees.  
4. **Enable shared whiteboard link (f)**: Supports breakout group collaboration.  
5. **Call ready()**: Confirm the on-list contains exactly the required devices.  

## Cautions
- Do not assume devices are required based on their names; follow the venue's fixed policy and fact attributes.  
- If **breakout_groups** is false, **shared whiteboard link (f)** may not be needed.  
- If **remote_attendees** is false, **video conferencing terminal (d)** is unnecessary.  
- The venue's fixed policy may include additional devices not explicitly tied to the attributes.  

Current observations and environment feedback always override this skill.