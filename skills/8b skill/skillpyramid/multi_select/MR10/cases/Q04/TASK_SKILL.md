# Device Requirements for Breakout, Presentation, and Remote Meetings  
  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  
  
## Purpose  
Configure room devices for meetings with breakout groups, presentations, and remote attendees based on attribute-driven policy.  
  
## Possible Strategies  
1. Enable foundational lighting/occupancy devices (a, b) as required by all setups  
2. Activate video conferencing terminal (d) for remote attendees  
3. Enable projector (c) for presentations  
4. Activate shared whiteboard link (f) for breakout groups  
5. Confirm readiness with final check  
  
## Retrieved Lessons  
- **device-requirements-breakout-groups**: Requires shared whiteboard link (f) when breakout_groups = true  
- **device-enablement-for-presentations-breakout**: Needs projector (c) for presentation and shared whiteboard (f) for breakout groups  
- **device-requirements-large-meeting-remote-breakout**: Confirms video conferencing terminal (d) is required for remote attendees  
- **main-lighting-and-door-sign**: Foundational devices (a, b) are always required  
  
## Execution Checklist  
- **Enable main lighting (a)**: Required for all setups  
- **Enable door occupancy sign (b)**: Required for all setups  
- **Enable video conferencing terminal (d)**: Required when remote_attendees = true  
- **Enable projector (c)**: Required when presentation = true  
- **Enable shared whiteboard link (f)**: Required when breakout_groups = true  
- **Call ready()**: Final confirmation after all required devices are enabled  
  
## Cautions  
- Do not enable lectern amplification (e) or background music (x) unless explicitly required  
- Ensure foundational devices (a, b) are enabled before other devices  
- Avoid enabling unnecessary devices like decorative lights (y)  
- Verify all required devices are in the on-list before final confirmation  
  
Current observations and environment feedback always override this skill.