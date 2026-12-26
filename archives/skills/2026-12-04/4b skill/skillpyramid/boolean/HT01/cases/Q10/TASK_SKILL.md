# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate hotel for a business trip based on company travel policy conditions.

## Possible Strategies
1. Evaluate conditions in order (a, b, c):
   - **a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - **b**: Arrival by train (not bus, flight, or car).
   - **c**: Stay covers at least three consecutive nights.
2. If none of the conditions are true, use the default (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht01-h17**: When arrival is by train (b is true), the hotel is not Songting Hotel.
- **HT-ht01-h20**: If the stay is for at least three nights (c is true), the hotel is Hechuan Hotel.
- **HT-ht01-h12**: If all conditions are false, the default is Qinglan Hotel.

## Execution Checklist
1. **Check Condition a**:
   - Meeting starts before 09:00 on the day after check-in.
   - If true, apply a's rule (Hechuan Hotel).
2. **Check Condition b**:
   - Arrival by train (not bus, flight, or car).
   - If true, apply b's rule (exclude Songting Hotel).
3. **Check Condition c**:
   - Stay covers at least three consecutive nights.
   - If true, apply c's rule (Hechuan Hotel).
4. **Default**:
   - If none of the conditions are true, select Qinglan Hotel.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).
- Verify that all facts (a, b, c, d, e, f) are correctly applied to avoid misalignment with policy.
- If the lead guest's arrival time is before 22:00, condition d is false.
- If the lead guest is traveling alone (f is false), condition f is false.
- If the lead guest is visiting the city for the first time (e is true), condition e is true.

Current observations and environment feedback always override this skill.