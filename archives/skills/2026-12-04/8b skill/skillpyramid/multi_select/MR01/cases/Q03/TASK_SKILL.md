# Attribute-Driven Room Configuration for Meeting Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (presentation, breakout_groups) using venue policy rules, ensuring required devices are on and others are off.

## Possible Strategies
1. Evaluate booking attributes: `presentation: true`, `breakout_groups: true`
2. Apply policy rules from `attribute-driven-device-configuration` for breakout groups and presentations
3. Adjust devices `c` and `e` based on observed failure patterns from similar scenarios
4. Verify final state matches required configuration

## Retrieved Lessons
- **attribute-driven-device-configuration**: Use attribute-based rules for device states
- **multi-select-mr01-r18**: When `breakout_groups` is true, devices `c` and `e` should be off
- **multi-select-mr01-r07**: For large meetings with breakout groups, devices `a`, `b`, and `e` should be on

## Execution Checklist
1. **Check device `e`**: It is currently on but should be off for breakout groups
   - Command: `set_device("e", false)`
2. **Check device `c`**: It is currently off but should be on for presentations
   - Command: `set_device("c", true)`
3. **Verify device `d`**: No explicit rule requires it to be off, so leave as is
4. **Confirm readiness**: Call `ready()` after adjustments

## Cautions
- The policy may require additional adjustments not covered by observed patterns
- Avoid turning off devices not explicitly mentioned in policy rules
- Reserve one call to finalize with `ready()`

Current observations and environment feedback always override this skill.