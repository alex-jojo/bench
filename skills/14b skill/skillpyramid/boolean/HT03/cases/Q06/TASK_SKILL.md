# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on the company's travel policy, which evaluates conditions in a specific order.

## Possible Strategies
Evaluate conditions in the order a → d → e. If a is true, select Songting Hotel. If a is false but d is true, select Yunbo Hotel. If a and d are false but e is true, select Songting Hotel. If all are false, use the default.

## Retrieved Lessons
- HT-ht03-h09: Maps condition a (early meeting) to Songting Hotel
- HT-ht03-h02: Maps condition d (late arrival) to Yunbo Hotel
- HT-ht03-h10: Maps e (first visit) + d (late arrival) to Songting Hotel

## Execution Checklist
1. Check if condition a is true: Meeting starts strictly before 09:00 on the morning after check-in. 
   - In this case: First meeting is at 08:45 → a = true
2. If a is true, select Songting Hotel (HT-ht03-h09)
3. If a is false, check condition d: Arrival at or after 22:00 on check-in date
   - In this case: Arrival is 00:20 on the day after check-in → d = true
4. If d is true, select Yunbo Hotel (HT-ht03-h02)
5. If d is false, check condition e: First visit to the destination
   - In this case: Lead guest has visited before → e = false
6. If all conditions a, d, e are false, use the default hotel (not specified in this case)

## Cautions
- Strictly follow evaluation order: a → d → e. Earlier conditions override later ones.
- Ensure arrival times are interpreted in local destination time.
- Default hotel must be explicitly defined in policy documentation if all conditions are false.

Current observations and environment feedback always override this skill.