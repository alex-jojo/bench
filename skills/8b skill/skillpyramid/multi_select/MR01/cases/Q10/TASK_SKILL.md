# Attribute-Driven Room Configuration Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups, presentation, remote_attendees) using venue policy rules. Ensures required devices are on, others are off, and confirms readiness.

## Possible Strategies
1. Evaluate attributes to determine target device states
2. Compare with current on-list (a,b,c,d,f)
3. Sequentially adjust switches while preserving policy constraints
4. Confirm readiness when all required devices are on and others are off

## Retrieved Lessons
- **Attribute priority**: When multiple attributes apply, breakout_groups overrides presentation/remote_attendees for devices c and d
- **Device states**:
  - a/b must remain on for all active attributes
  - c/d/f must be turned off due to breakout_groups requirements
  - e remains off (not in initial on-list)
- **Policy constraints**: Cannot resolve conflicts between attributes (e.g., breakout_groups vs. training)

## Execution Checklist
1. **Check current state**: Devices a,b,c,d,f are on
2. **Adjust device c**:
   - Set device c to off (required by breakout_groups)
   - Call `set_device("c", false)`
   - Verify with `ready()`
3. **Adjust device d**:
   - Set device d to off (required by breakout_groups)
   - Call `set_device("d", false)`
   - Verify with `ready()`
4. **Adjust device f**:
   - Set device f to off (required by breakout_groups)
   - Call `set_device("f", false)`
   - Verify with `ready()`
5. **Confirm readiness**:
   - Ensure only devices a and b are on
   - Call `ready()` with calls_left > 0

## Cautions
- Assumes policy rules prioritize breakout_groups over presentation/remote_attendees for conflicting devices
- Requires explicit device catalog knowledge not provided in context
- Cannot resolve conflicts between attributes (e.g., breakout_groups vs. training)
- Final verification must confirm all required devices are on and others are off
Current observations and environment feedback always override this skill.