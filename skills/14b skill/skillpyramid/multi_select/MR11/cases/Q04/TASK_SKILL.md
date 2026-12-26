# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for sessions with specific attributes (presentation, remote_attendees, breakout_groups).

## Possible Strategies
Evaluate session attributes against attribute-specific device activation rules derived from historical records and retrieved skills. Enable devices sequentially and confirm readiness.

## Retrieved Lessons
- **device-configuration-attribute-based**: Provides explicit rules for mapping attributes to devices (e.g., presentation → projector + lectern amplification).
- **multi-select-mr11-r08**: Highlights the importance of breakout groups and remote attendees in device selection.
- **multi-select-mr11-r10**: Confirms that main lighting is required for sessions with presentations, but this is not explicitly stated in the policy.

## Execution Checklist
1. **Identify session attributes**:
   - presentation: true
   - remote_attendees: true
   - breakout_groups: true
   - large_meeting: false
   - training: false

2. **Map attributes to required devices**:
   - **presentation** → enable projector (c) and lectern amplification (e)
   - **remote_attendees** → enable video conferencing terminal (d)
   - **breakout_groups** → enable shared whiteboard link (f)
   - **large_meeting** (false) → no action
   - **training** (false) → no action

3. **Enable devices sequentially**:
   - Enable `c` (Projector)
   - Enable `e` (Lectern amplification)
   - Enable `d` (Video conferencing terminal)
   - Enable `f` (Shared whiteboard link)

4. **Confirm readiness**:
   - Call `ready()` once all required devices are enabled.

## Cautions
- Do not assume device requirements based solely on device names (e.g., "main lighting" is not automatically required unless explicitly linked to an attribute).
- Verify all attributes are correctly interpreted from the booking profile.
- Ensure no extra devices are enabled beyond those required by the attribute rules.

Current observations and environment feedback always override this skill.