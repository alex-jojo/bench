# Condition-Priority Hotel Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. Evaluate conditions in strict priority order (a → b → c):
   - **Condition a**: Check if the first meeting after check-in starts strictly before 09:00 (08:59 is true, 09:00 and 09:10 are false).
   - **Condition b**: Verify if the lead guest's intercity leg is a train (true for train, false for coach, flight, or car).
   - **Condition c**: Confirm if the booking covers at least three consecutive nights.
2. Select the hotel associated with the first true condition.
3. If all conditions (a-c) are false, apply the default selection (Qinglan Hotel).

## Retrieved Lessons
- **Condition evaluation order**: Conditions must be evaluated in fixed priority order (a → b → c). No condition overrides earlier conditions in the sequence.
- **Default fallback**: Qinglan Hotel is only used when all primary conditions (a-c) are false.
- **Interpretation of facts**: 
  - **Condition a**: Meeting at 09:10 is false (after 09:00 cutoff).
  - **Condition b**: Arrival by car is false (train required for true).
  - **Condition c**: Two-night stay is false (three nights required).

## Execution Checklist
1. **Verify meeting time**: Confirm the first meeting after check-in starts at 09:10 (condition a is false).
2. **Check intercity transport**: Confirm arrival by car (condition b is false).
3. **Confirm stay duration**: Confirm two consecutive nights (condition c is false).
4. **Apply default**: Since all conditions (a-c) are false, select Qinglan Hotel as the default.

## Cautions
- **Condition interpretation**: Ensure strict adherence to time thresholds (e.g., 09:00 cutoff for condition a).
- **Transport type**: Distinguish between train (true) and car (false) for condition b.
- **Stay duration**: Verify exact night count (three required for condition c).
- **Default application**: Only use Qinglan Hotel when all conditions (a-c) are explicitly false.

Current observations and environment feedback always override this skill.