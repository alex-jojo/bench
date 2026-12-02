# Meeting Room Configuration Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to a fixed setup policy for bookings with breakout groups, presentations, and remote attendees.

## Possible Strategies
1. Apply breakout group rules (devices a and b must be on)
2. Apply presentation rules (devices a, b, c, e must be on)
3. Apply remote attendee rules (devices d and x must be off)
4. Verify all non-required devices are off
5. Confirm readiness when all targets are met

## Retrieved Lessons
- Breakout groups require devices a and b to be on (R01, R07)
- Presentation requires devices a, b, c, e to be on (R09)
- Remote attendees require devices d and x to be off (R09)
- Devices not explicitly required should be turned off (R01, R15)

## Execution Checklist
1. Check initial on-list: a, b, d, e are on
2. Turn on device c (required for presentation)
3. Turn off device d (required for remote attendees)
4. Verify devices a, b, c, e are on
5. Verify devices d, x, y are off
6. Call ready() when all targets are met

## Cautions
- Do not assume device functions from catalog IDs
- Always verify against current booking attributes
- If initial state already matches target, call ready() immediately
- Limited data may cause incomplete rules (e.g., device y status)

Current observations and environment feedback always override this skill.