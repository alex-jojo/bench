# Meeting Room Configuration for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on the active attributes: breakout_groups (true) and presentation (true), ensuring required devices are on and others off.

## Possible Strategies
Evaluate combinations of breakout_groups and presentation attributes to determine device states. Use provisional rules from historical trajectories to guide device configuration.

## Retrieved Lessons
- **attribute-based-device-configuration**: Use combinations of up to two booking attributes (e.g., breakout_groups + presentation) to determine device states.
- **multi-select-mr07-r13**: Presentation requires device a to be on. Breakout groups may require devices b, c, e, f to be on.
- **multi-select-mr07-r02**: Breakout groups require devices e and f to be on, and devices a and x to be off.

## Execution Checklist
1. **Identify active attributes**: breakout_groups (true) and presentation (true).
2. **Apply breakout_groups rules**:
   - Turn on devices e and f (required for breakout groups).
   - Turn off device a (if not required by presentation).
3. **Apply presentation rules**:
   - Ensure device a remains on (required for presentation).
4. **Verify device states**:
   - Required devices (a, b, e, f) should be on.
   - Non-required devices (d, x) should be off.
5. **Call ready()** when all required devices are on and others are off.

## Cautions
- Requires explicit device-attribute mappings not fully provided in context.
- Conflicts between attributes (e.g., breakout_groups requiring a off vs. presentation requiring a on) may need environment feedback to resolve.
- If no rules apply to the current attribute combination, use environment feedback to determine device states.

Current observations and environment feedback always override this skill.