

```markdown
# Skill: Device Selection for Booking

## Application Procedure
1. **Enable devices** based on the following rules:
   - **Training (true)** → Enable **Lectern amplification (e)**.
   - **Remote attendees (true)** → Enable **Video conferencing terminal (d)**.
   - **Large meeting (true)** → Enable **Main lighting (a)**.
   - **Breakout groups (true)** → Enable **Shared whiteboard link (f)**.
   - **Presentation (true)** → Enable **Projector (c)**.
   - **Large meeting (true)** → Enable **Door occupancy sign (b)** (unresolved case).
2. **Confirm readiness** by calling `ready()` only when the on-list contains exactly the required devices. Missing or extra devices cause failure.

## Conditional Rules
- **Training (true)**:  
  - **Lectern amplification (e)** is required for audio support in training sessions.
- **Remote attendees (true)**:  
  - **Video conferencing terminal (d)** is required for remote participation.
- **Large meeting (true)**:  
  - **Main lighting (a)** is required for visibility in large groups.  
  - **Door occupancy sign (b)** is included but unverified by facts (unresolved case).
- **Breakout groups (true)**:  
  - **Shared whiteboard link (f)** is required for collaborative tools.
- **Presentation (true)**:  
  - **Projector (c)** is required for visual support.
- **Breakout groups (true) and large meeting (true)**:  
  - **Shared whiteboard link (f)** and **Main lighting (a)** are required for group work and visibility.

## Unresolved Cases
- **Door occupancy sign (b)**:  
  - Enabled in some trajectories but not explicitly required by facts. Its inclusion may stem from venue policies or logistical reasons, but no fact directly links it to the conditions.
- **Projector (c)**:  
  - Required if **presentation (true)**, but included in some trajectories when **presentation (false)**. The evidence does not confirm its necessity in all cases.

## Required Devices
Based on the facts and evidence:
- **Main lighting (a)**: Required for large meetings.
- **Lectern amplification (e)**: Required for training sessions.
- **Video conferencing terminal (d)**: Required for remote attendees.
- **Shared whiteboard link (f)**: Required for breakout groups.
- **Door occupancy sign (b)**: Included but unverified by facts.
- **Projector (c)**: Required if presentation is true, but may be untested in some cases.

## Notes
- **Background music (x)** and **Decorative lights (y)** are not required by the facts and are excluded unless explicitly needed.
- **Training (true)** and **large meeting (true)** are critical for enabling **a**, **e**, and **d**.
- **Breakout groups (true)** and **remote attendees (true)** are key for enabling **f** and **d**, respectively.
```