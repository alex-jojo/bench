# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device enablement based on booking attributes for a meeting room when no flags are active (all attributes false)

## Possible Strategies
Evaluate booking attributes against the fixed setup policy, enable required devices once, then confirm readiness

## Retrieved Lessons
- device-enablement-attributes: Core logic maps devices to booking attributes (d for remote_attendees, c for presentation, f for breakout_groups, a/b for large_meeting, e for training)
- multi-select-mr06-r19: Demonstrates attribute-driven device enablement patterns

## Execution Checklist
1. Check all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. For each attribute, enable corresponding devices if attribute is true:
   - remote_attendees → enable d
   - presentation → enable c
   - breakout_groups → enable f
   - large_meeting → enable a and b
   - training → enable e
3. Confirm no devices are enabled when their corresponding attributes are false
4. Call ready() when all required devices are enabled and no extraneous devices are present

## Cautions
- Do not assume device requirements based on common names; strictly follow setup policy
- Avoid enabling devices when their requirement conditions are not met
- All devices start off, and each enablement is permanent
- The final on-list must exactly match required devices for the booking attributes

Current observations and environment feedback always override this skill.