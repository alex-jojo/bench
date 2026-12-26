# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on six predefined conditions (a-f) and their evaluation order.

## Possible Strategies
Evaluate conditions in the order of a → d → c using the core condition evaluation logic. If condition a is true (early meeting), select the hotel mapped to a. If a is false but d is true (arrival after 22:00), select Yunbo Hotel. If d is false but c is true (three-night stay), select Qinglan Hotel. If none are true, use the default.

## Retrieved Lessons
- **ht-ht02-h17**: Selects Yunbo Hotel when condition d (arrival at or after 22:00) is the first true condition.
- **HT-ht02-h19**: Selects Qinglan Hotel when conditions d (arrival after 22:00) and c (three-night stay) are both true.
- **ht-ht02-h18**: Selects Songting Hotel when condition e (first visit) is the first true condition.
- **ht-ht02-h04**: Excludes Qinglan Hotel when condition a (early meeting) is true and e (first visit) is false.

## Execution Checklist
1. Check if condition a (meeting starts before 09:00 on day after check-in) is true. 
   - In this case, the meeting starts at 08:30, so **a is true**.
2. If a is true, select the hotel mapped to condition a (not explicitly defined in retrieved skills, but inferred as default).
3. If a is false, check condition d (arrival at or after 22:00 on check-in date). 
   - Arrival is at 23:00, so **d is true**.
4. If d is true, select **Yunbo Hotel**.
5. If d is false, check condition c (three consecutive nights). 
   - Stay is for 3 nights, so **c is true**.
6. If c is true, select **Qinglan Hotel**.
7. If none of a, d, or c are true, use the default hotel (not specified in retrieved skills).

## Cautions
- Ensure conditions are evaluated in strict order: a → d → c.
- Arrival time must be compared precisely to the 22:00 cutoff.
- Verify three-night stay requirement is met.
- Default hotel selection is not explicitly defined in retrieved skills and may require additional context.

Current observations and environment feedback always override this skill.