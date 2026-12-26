# Large Meeting Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for large meetings according to the venue's fixed setup policy, ensuring required devices are on and non-required devices are off

## Possible Strategies
1. Identify required devices for large meetings by cross-referencing retrieved skills
2. Turn off non-required devices (c, e, y, f) based on historical patterns
3. Ensure required devices (a, b, d) are on
4. Confirm readiness with ready() call after all adjustments

## Retrieved Lessons
- From multi-select-mr04-r09: Large meetings often require devices a, b, e on but this may vary with presentation status
- From multi-select-mr04-r12: Non-required devices like c and y should be turned off in meeting scenarios
- From multi-select-mr04-r07: Device e is often turned off during training sessions, suggesting it may not be needed for large meetings

## Execution Checklist
1. Check current on-list: [c, e, f, y] (initial observation)
2. Turn off devices c, e, y, f if they are on
3. Turn on devices a, b, d if they are not already on
4. Verify final on-list contains [a, b, d] and excludes [c, e, f, y]
5. Call ready() when all required devices are on and others are off

## Cautions
- Device requirements for large meetings may depend on other attributes not explicitly mentioned
- Device f should be off when breakout_groups is false
- Historical records show that device e is often turned off in meeting scenarios
- Always verify final state matches the target policy before calling ready()

Current observations and environment feedback always override this skill.