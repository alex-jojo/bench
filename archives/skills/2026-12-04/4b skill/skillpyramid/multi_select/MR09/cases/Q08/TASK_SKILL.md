# Setup Room for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting by turning on required devices and turning off others based on booking attributes and initial device state.

## Possible Strategies
1. Identify devices required for large_meeting (true) and other attributes.
2. Check initial on-list against target state.
3. Adjust devices as needed and call ready() once complete.

## Retrieved Lessons
- **multi-select-mr09-r09**: Large meeting requires devices a, b, c to be on when presentation is true. Since presentation is false, this skill is not directly applicable.
- **multi-select-mr09-r10**: For large_meeting (true) and remote_attendees (false), devices a, c, e, f should be on. y should be off.
- **multi-select-mr09-r07**: y is not required for large_meeting and should be turned off.

## Execution Checklist
1. Check if device `a` is on. If not, turn it on.
2. Check if device `b` is on. If not, turn it on.
3. Check if device `d` is on. If not, turn it on.
4. Check if device `y` is on. If yes, turn it off.
5. Call ready() once all required devices are on and others are off.

## Cautions
- Assumes device catalog aligns with attributes; no breakout groups needed here.
- If all switches start correct, call ready immediately.
- Environment feedback always overrides this skill.