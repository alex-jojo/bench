# Setup Meeting Room by Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes for a large meeting, ensuring all required devices are on and others are off.

## Possible Strategies
1. Verify booking attributes (large_meeting=true)
2. Identify required devices based on policy rules
3. Compare current device states with target configuration
4. Sequentially adjust switches to match target state
5. Confirm readiness when all requirements are met

## Retrieved Lessons
- Use the fixed policy rules from device-configuration-by-attributes to determine device states
- Prioritize large_meeting attribute over other attributes when conflicts arise
- Always-on devices (a, b) must be explicitly turned on for large meetings
- Devices c, f, y require specific attribute checks for their states

## Execution Checklist
- Check current device states: c, e, f, y are on
- Turn on device 'a' (required for large meetings)
- Turn on device 'b' (required for large meetings)
- Turn off device 'c' (presentation/training false)
- Turn off device 'f' (training/breakout_groups false)
- Confirm device 'y' remains on (large_meeting true overrides remote_attendees)
- Call ready() when all required devices are on and others are off

## Cautions
- Follow strict attribute-based rules exactly
- Verify device states after each adjustment
- Reserve one call for the final ready() confirmation
- The policy prioritizes large_meeting over other attributes for conflicting devices

Current observations and environment feedback always override this skill.