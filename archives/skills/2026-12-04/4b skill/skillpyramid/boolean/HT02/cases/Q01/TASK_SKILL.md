# Select Hotel Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition in the evaluation sequence (a, b, c, d, e, f), with a fallback to the default option when no conditions are met.

## Possible Strategies
1. Check condition a (meeting before 09:00) first. If true, select Songting Hotel via reuse of HT-ht02-h01.
2. If condition a is false, check condition b (train arrival). If true, select Hechuan Hotel via HT-ht02-h14.
3. If condition b is false, check condition c (three consecutive nights). If true, select Hechuan Hotel via HT-ht02-h18.
4. If all conditions are false, default to Qinglan Hotel.

## Retrieved Lessons
- HT-ht02-h01: Select Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht02-h14: Select Hechuan Hotel when condition b (train arrival) is true and is the first valid condition.
- HT-ht02-h18: Use condition c (three consecutive nights) to select Hechuan Hotel if conditions a and b are false.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - If true, [reuse skill: HT-ht02-h01 | when: a is true | provides: Songting Hotel].
   - If false, proceed to check condition b.
2. **Check condition b**: Lead guest's final intercity leg is a train (true for train, false for bus, flight, or car).
   - If true, select Hechuan Hotel.
   - If false, proceed to check condition c.
3. **Check condition c**: Booking covers at least three consecutive nights.
   - If true, select Hechuan Hotel.
   - If false, proceed to check condition d.
4. **Check condition d**: Arrival at or after 22:00 on check-in date.
   - If true, select Hechuan Hotel.
   - If false, proceed to check condition e.
5. **Check condition e**: Lead guest's first visit to destination.
   - If true, select Hechuan Hotel.
   - If false, proceed to check condition f.
6. **Check condition f**: At least two people on the trip.
   - If true, select Hechuan Hotel.
   - If false, default to Qinglan Hotel.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The default is only used when all three conditions (a, b, c) are false.
- Ensure all six facts are applied exactly once.
- If condition a is true, it overrides conditions b, c, d, e, f.
- If condition b is true but condition a is also true, condition a takes precedence.
- If condition d is true but condition a is false, condition d may override condition b.
- Always prioritize the first true condition in the evaluation sequence.

## Reuse Plan
[reuse skill: HT-ht02-h01 | when: the workflow needs HT-ht02-h01 | provides: **Skill:** When condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Songting Hotel** via reuse. This is confirmed by the example where **a** was true and the correct label was **Songting Hotel**.]