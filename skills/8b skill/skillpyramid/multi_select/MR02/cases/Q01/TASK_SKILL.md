# Meeting Room Setup for Standard In-Person Meetings

This skill provides a reference for planning standard in-person meetings without presentations, remote attendees, training, large groups, or breakout sessions. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a basic in-person meeting by enabling only essential devices when no special attributes are active.

## Possible Strategies
1. Confirm all flags (presentation, remote_attendees, training, large_meeting, breakout_groups) are false
2. Enable main lighting for visibility
3. Avoid enabling non-essential devices like projectors or video conferencing terminals
4. Use the `ready()` function to confirm the room is properly set up

## Retrieved Lessons
- When all flags are inactive, main lighting is always required for visibility
- Door occupancy signs are not needed for standard meetings without remote attendees
- Projectors, video conferencing terminals, and other specialized equipment are unnecessary when no presentations or remote participation are planned

## Execution Checklist
1. Verify `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all false
2. Enable device `a` (Main lighting) to ensure proper illumination
3. Call `ready()` to confirm the room setup

## Cautions
- Avoid enabling devices not explicitly required by the policy
- Do not assume additional requirements based on device names
- Always verify the final on-list contains exactly the required devices before confirming readiness

Current observations and environment feedback always override this skill.