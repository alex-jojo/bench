# Configure Room for Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (presentation, remote_attendees, breakout_groups) and ensure all required devices are on while others are off.

## Possible Strategies
1. Check booking attributes (presentation, remote_attendees, breakout_groups)
2. Apply device configuration rules from the policy
3. Adjust switches one at a time using set_device
4. Call ready() when all required devices are on and others are off

## Retrieved Lessons
- Use booking attributes to determine device states
- Apply rules for presentation, remote_attendees, and breakout_groups
- Ensure required devices are on and others are off
- Handle conflicting attribute requirements by prioritizing explicit rules

## Execution Checklist
1. **Check Attributes**: 
   - presentation: true
   - remote_attendees: true
   - breakout_groups: true

2. **Required Devices**:
   - Turn on: a, b, d, f, x
   - Turn off: e, y

3. **Adjust Devices**:
   - Set device `e` to false (initially on)
   - Set device `f` to true (initially off)
   - Set device `x` to true (initially off)
   - Set device `y` to false (initially off)

4. **Verify State**:
   - Confirm all required devices are on (a, b, d, f, x)
   - Confirm non-required devices are off (e, y)

5. **Final Check**:
   - Call ready() when configuration is complete

## Cautions
- Conflicting attribute requirements may require prioritizing explicit rules
- Verify device states after each adjustment
- Ensure no more than 12 tool calls are used
- Handle device conflicts by following the most specific attribute rule

Current observations and environment feedback always override this skill.