# Meeting Room Attribute Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting by applying attribute-driven policy rules, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify required devices for large_meeting (a, b, e) and non-required devices (c, f, y)
2. Adjust devices one at a time using set_device() based on policy
3. Verify final state matches target configuration before calling ready()

## Retrieved Lessons
- **attribute-driven-device-configuration**: Large meetings require devices a, b, e to be on; f, y must be off
- **multi-select-mr01-r04**: Explicitly turn off f/y for large meetings; a/b must be on
- **multi-select-mr01-r11**: Confirm devices b, d, e are on for remote/large meetings (though d not required here)

## Execution Checklist
1. **Check initial state**: Devices c, e, f, y are on
2. **Activate required devices**:
   - Set device a to on (currently off)
   - Set device b to on (currently off)
3. **Deactivate non-required devices**:
   - Set device c to off (currently on)
   - Set device f to off (currently on)
   - Set device y to off (currently on)
4. **Verify final state**:
   - Confirm a, b, e are on
   - Ensure c, f, y are off
5. **Call ready()** when all adjustments are complete

## Cautions
- Limited to 12 tool calls including final ready()
- Policy prioritizes large_meeting requirements over initial states
- Do not activate devices not specified in policy for this attribute combination
- Verify each change with ready() after each set_device call

Current observations and environment feedback always override this skill.