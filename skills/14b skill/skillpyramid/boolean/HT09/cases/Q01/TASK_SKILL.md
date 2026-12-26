# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on company travel policy conditions, using a prioritized evaluation of logical conditions.

## Possible Strategies
Evaluate conditions in the sequence [a (early meeting), e AND d (first visit + late arrival), b (train arrival)], selecting the corresponding hotel for the first true condition. If all are false, use the default hotel.

## Retrieved Lessons
- HT-ht09-h20: Hechuan Hotel is selected when condition d (arrival after 22:00) is the first true condition.
- evaluate-first-true-condition-for-hotel-selection: Conditions must be evaluated in the exact order [a, e AND d, b, c, default].
- HT-ht09-h12: Yunbo Hotel is selected when both b (train arrival) and e (first visit) are true.
- HT-ht09-h04: Qinglan Hotel is excluded when e AND d are true.
- HT-ht09-h10: Songting Hotel is selected when a (early meeting) is true and f (multiple travelers) is false.

## Execution Checklist
1. Evaluate condition **a**: Is the first meeting the morning after check-in before 09:00?  
   - In this case: **True** (meeting at 08:45).
2. If **a** is false, evaluate **e AND d**: Is this the lead guest's first visit **and** arrival after 22:00?  
   - In this case: **False** (e is false, d is false).
3. If **e AND d** is false, evaluate **b**: Did the lead guest arrive by train?  
   - In this case: **False** (arrival was by flight).
4. If all above are false, use the **default** hotel (Songting Hotel).

## Cautions
- This instance's conditions prioritize **a** (early meeting) as true, overriding other conditions.
- The default hotel (Songting Hotel) is only used when **a**, **e AND d**, and **b** are all false.
- The lead guest's solo travel (f is false) aligns with Songting Hotel selection when a is true.

Current observations and environment feedback always override this skill.