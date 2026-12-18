# Hotel Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on priority conditions (a → b → c) and default fallback when no conditions apply.

## Possible Strategies
1. Evaluate conditions in strict priority order (a → b → c)
2. Apply default selection (Qinglan Hotel) if all conditions fail

## Retrieved Lessons
- Use a→b→c evaluation order with Qinglan Hotel as default
- Conditions must be evaluated in fixed priority order
- Default selection only applies when all primary conditions (a-c) are false

## Execution Checklist
1. **Check meeting time (a)**: First meeting starts at 09:10 → **false** (meets 09:00 threshold)
2. **Check intercity transport (b)**: Arrived by car → **false** (b is false for car)
3. **Check stay duration (c)**: 2 consecutive nights → **false** (requires at least 3 nights)
4. **Default selection**: All conditions (a-c) are false → Select **Qinglan Hotel**

## Cautions
- Assumes condition parameters are accurately mapped from scenario text
- Requires precise time comparisons for conditions a and d
- Default selection is only used when all primary conditions (a-c) are false

Current observations and environment feedback always override this skill.