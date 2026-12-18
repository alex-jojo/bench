# Device Requirements for Presentation Room Setup  
  
## Purpose  
Configures room devices for meetings featuring presentations, prioritizing lighting, presentation equipment, and occupancy indicators based on fixed setup policies.  
  
## Possible Strategies  
1. Verify `presentation = true` and other attributes (`remote_attendees = false`, `training = false`, etc.)  
2. Enable foundational devices:  
   - Main lighting (a) for basic illumination  
   - Door occupancy sign (b) for attendance tracking  
   - Projector (c) for visual presentation support  
3. Avoid enabling non-essential devices like video conferencing terminal (d) or shared whiteboard link (f) due to false `remote_attendees` and `breakout_groups` flags  
4. Confirm readiness with final check  
  
## Retrieved Lessons  
- **device-enablement-training-presentation**: Lighting/occupancy basics are always required for training sessions, which aligns with foundational setup here  
- **device-enablement-for-presentations-breakout**: Presentation core equipment (projector) is required when `presentation = true`, even without breakout groups  
  
## Execution Checklist  
- **Verify presentation status**: Confirm `presentation = true` in booking details  
- **Enable main lighting (a)**: Required for all meetings, including presentations  
- **Activate door occupancy sign (b)**: Mandatory for attendance tracking per venue policy  
- **Enable projector (c)**: Necessary for visual presentation support  
- **Call ready()**: Final confirmation after enabling all required devices  
  
## Cautions  
- Do not include video conferencing terminal (d) or shared whiteboard link (f) despite their utility in other scenarios, as `remote_attendees = false` and `breakout_groups = false`  
- Avoid enabling decorative lights (y) or background music (x) as they are not part of foundational setup  
- Ensure no extra devices are enabled beyond [a, b, c] to prevent configuration errors  
- Always verify the on-list contains exactly ['a', 'b', 'c'] before final confirmation  
  
Current observations and environment feedback always override this skill.