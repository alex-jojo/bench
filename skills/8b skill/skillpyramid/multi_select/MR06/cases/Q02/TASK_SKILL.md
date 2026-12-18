# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and venue policy to ensure all required equipment is enabled before confirming readiness.

## Possible Strategies
1. Enable main lighting (a) as it's always required
2. Check if presentation requires projector (c)
3. Verify if training requires additional equipment (e)
4. Confirm no remote attendees or breakout groups need special setup
5. Final confirmation with ready() command

## Retrieved Lessons
- Main lighting (a) is always required for basic room readiness
- Projector (c) is required for presentations (presentation = true)
- Lectern amplification (e) is only required for training sessions (training = true)
- Video conferencing terminal (d) and shared whiteboard link (f) are not needed with remote_attendees = false and breakout_groups = false
- Door occupancy sign (b) and decorative lights (y) are not required for small in-person meetings

## Execution Checklist
1. Enable device a (Main lighting) - Always required
2. Enable device c (Projector) - Required for presentation = true
3. Verify no other devices are needed (b, d, e, f, x, y)
4. Call ready() to confirm setup

## Cautions
- Do not assume device requirements based on attribute names
- Follow venue-specific policy overrides
- Avoid enabling unnecessary devices like decorative lights (y) or background music (x)
- Confirm all required devices are enabled before final confirmation

Current observations and environment feedback always override this skill.