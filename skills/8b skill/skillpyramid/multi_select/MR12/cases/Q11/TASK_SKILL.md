# Configure Room for Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (training, breakout_groups, remote_attendees, presentation, large_meeting) and initial device states to ensure all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes to determine required devices
2. Apply device state rules based on attribute combinations
3. Adjust devices that are in incorrect states
4. Verify all required devices are on and others are off

## Retrieved Lessons
- Use booking attributes to determine device requirements
- Apply device state rules for each attribute:
  - **Training (true)**: Turn on `a`, `c`; turn off `f`, `x`
  - **Breakout Groups (true)**: Turn on `b`, `d`; turn off `f`, `y`
  - **Remote Attendees (true)**: Turn on `a`, `d`, `f`; turn off `f`, `x`
  - **Presentation (true)**: Turn on `x`, `b`; turn off `f`, `x`
  - **Large Meeting (true)**: Turn on `a`, `b`, `f`; turn off `d`, `y`

## Execution Checklist
1. Check current device state: `x`, `y` are on
2. Apply rules for all true attributes:
   - Training: Turn on `a`, `c`; turn off `f`, `x`
   - Breakout Groups: Turn on `b`, `d`; turn off `f`, `y`
   - Remote Attendees: Turn on `a`, `d`, `f`; turn off `f`, `x`
   - Presentation: Turn on `x`, `b`; turn off `f`, `x`
   - Large Meeting: Turn on `a`, `b`, `f`; turn off `d`, `y`
3. Verify final device state:
   - Required devices: `a`, `b`, `c`, `f` should be on
   - Non-required devices: `d`, `x`, `y` should be off
4. Call `ready()` when all required devices are on and others are off

## Cautions
- Initial device states (`x`, `y`) may already be correct - verify before changing
- Policy rules may require multiple attributes to determine device states
- Conflicting attribute rules (e.g., training vs. presentation for `x`) must be resolved by applying all applicable rules

Current observations and environment feedback always override this skill.