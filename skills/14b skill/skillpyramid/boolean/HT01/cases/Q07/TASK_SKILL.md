# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy by evaluating conditions in a strict priority order.

## Possible Strategies
Evaluate conditions in the order a > d > e > c > b > f. Select the hotel mapped to the first true condition, or use the default if no conditions are true.

## Retrieved Lessons
- HT-ht01-h09: Qinglan Hotel is selected if condition c (3 consecutive nights) is the first true condition and condition b (train travel) is true.
- HT-ht01-h13: Qinglan Hotel is selected if condition d (arrival ≥22:00) is the first true condition.
- HT-ht01-h10: Hechuan Hotel is selected if condition d is the first true condition.
- evaluate-conditions-for-hotel-selection: Conditions must be evaluated in the strict priority order a > d > e > c > b > f.

## Execution Checklist
1. **Check condition a**: Determine if the first meeting starts strictly before 09:00 on the morning after check-in. If true, this is the first true condition.
2. **Check condition d**: If a is false, compare arrival time with 22:00 on the check-in date. If arrival is at or after 22:00, this is the first true condition.
3. **Check condition e**: If d is false, determine if this is the lead guest's first visit to the city.
4. **Check condition c**: If e is false, verify if the booking covers at least three consecutive nights.
5. **Check condition b**: If c is false, confirm if the lead guest's final intercity leg is by train (not coach, flight, or car).
6. **Check condition f**: If b is false, confirm if at least two people are on the trip.
7. **Select hotel**: 
   - If a is true, use the default hotel (Qinglan Hotel) as no mapping exists for a in the retrieved skills.
   - If d is true, select Qinglan Hotel (HT-ht01-h13) or Hechuan Hotel (HT-ht01-h10) based on internal policy.
   - If c is true and b is true, select Qinglan Hotel (HT-ht01-h09).
   - If b is true and f is true, select Yunbo Hotel (HT-ht01-h16).
   - If e is true and b is true, select Qinglan Hotel (HT-ht01-h18).
   - If all conditions are false, use the default hotel (Qinglan Hotel).

## Cautions
- Conditions must be evaluated in the strict priority order a > d > e > c > b > f.
- Interpreting "intercity coach" as false for condition b.
- Arrival time of 21:59 is false for condition d.
- Default hotel selection (Qinglan Hotel) is used when no conditions are true or when a condition (like a) is true but no mapping exists in retrieved skills.
- Ensure consistency with the allowed labels: ["Songting Hotel", "Yunbo Hotel", "Hechuan Hotel", "Qinglan Hotel"].

Current observations and environment feedback always override this skill.