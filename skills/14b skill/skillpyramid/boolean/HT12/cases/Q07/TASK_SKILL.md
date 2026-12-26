# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on a company's travel policy, evaluating conditions a-f in strict order.

## Possible Strategies
Evaluate conditions a-f sequentially (a → b → c → d → e → f) and select the first applicable hotel mapping. If all conditions are false, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- HT-ht12-h10: When condition a is true, Hechuan Hotel must be excluded.
- HT-ht12-h12: Condition a maps to Songting Hotel.
- HT-ht12-h14: Condition c (3+ nights) takes priority over d and e when true.
- ht-evaluate-conditions-in-order: Conditions must be evaluated in strict sequence.

## Execution Checklist
1. Check if the first meeting starts strictly before 09:00 on the morning after check-in (condition a):
   - If true, select Songting Hotel (HT-ht12-h12).
   - If false, continue to condition b.
2. Check if the lead guest's final intercity leg is a train (condition b):
   - If true, continue to condition c.
   - If false, continue to condition c.
3. Check if the booking covers at least three consecutive nights (condition c):
   - If true, select the hotel mapped to condition c.
   - If false, continue to condition d.
4. Check if the hotel arrival is at or after 22:00 on check-in date (condition d):
   - If true, select the hotel mapped to condition d.
   - If false, continue to condition e.
5. Check if this is the lead guest's first visit (condition e):
   - If true, select the hotel mapped to condition e.
   - If false, continue to condition f.
6. Check if at least two people are on the trip (condition f):
   - If true, select the hotel mapped to condition f.
   - If false, use the default hotel (Qinglan Hotel).

## Cautions
- Strictly follow the evaluation order a → b → c → d → e → f.
- Correctly interpret time thresholds (e.g., 09:00 is not "strictly before").
- Distinguish between intercity (train, bus, car) and local travel methods.
- When condition a is true, ensure Hechuan Hotel is excluded.

Current observations and environment feedback always override this skill.