# Conditional Hotel Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. Evaluate conditions in strict priority order: a (meeting time) → b (train arrival) → c (3-night stay)
2. Select hotel associated with the first true condition
3. Default to Qinglan Hotel if all conditions (a-c) are false

## Retrieved Lessons
- Condition a (meeting before 09:00) takes precedence over b (train arrival) and c (3-night stay)
- Train arrival (condition b) is true for conventional passenger trains
- 3 consecutive nights (condition c) is confirmed by the booking duration
- Arrival time (21:59) falls before 22:00 cutoff, making condition d false
- First visit status (e) is false due to prior visits
- Group size (f) is false as only the lead guest is traveling

## Execution Checklist
- Verify meeting starts at 08:59 (condition a is true)
- Confirm train arrival (condition b is true)
- Check 3-night booking (condition c is true)
- Ensure no conditions are true before applying default (Qinglan Hotel)

## Cautions
- Conditions must be evaluated in fixed priority order (a → b → c)
- Default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false
- Hotel-specific mappings are defined in implementing skills, but conflicting mappings are resolved via priority order and feedback

Current observations and environment feedback always override this skill.