# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for regular meetings without special requirements, ensuring alignment with foundational setup policies.

## Possible Strategies
1. Verify all meeting attributes are false (no presentation, remote attendees, training, large meeting, breakout groups)
2. Confirm no special device requirements apply based on attribute values
3. Enable foundational devices if required by policy
4. Confirm room readiness with final check

## Retrieved Lessons
- Device requirements must be strictly derived from policy, not attribute names
- Foundational devices like lighting and occupancy signs may have implicit requirements
- No special devices needed for regular in-person meetings without additional features

## Execution Checklist
- Check all attributes are false: presentation=false, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false
- Confirm no devices are required for regular meetings
- Call ready() to confirm room readiness with empty device list

## Cautions
- Avoid enabling devices based on attribute names alone
- Follow policy guidelines strictly for device requirements
- Ensure no unnecessary devices are included in the final configuration
- Regular meetings require minimal setup without special features

Current observations and environment feedback always override this skill.