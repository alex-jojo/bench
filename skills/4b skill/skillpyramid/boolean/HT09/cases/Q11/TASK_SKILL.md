# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a-f) when the lead guest's final intercity leg is a train.

## Possible Strategies
1. Check if the lead guest arrives by train (condition b is true). If so, select Hechuan Hotel.
2. If condition b is false, evaluate conditions a, c, d, e, f in order. The first true condition dictates the hotel selection.
3. If no conditions are true, use the default hotel (Qinglan Hotel).

## Retrieved Lessons
- HT-ht09-h09: Select Hechuan Hotel when condition b (train arrival) is true.
- HT-ht09-h01: Use the first true condition (a-f) for hotel selection when the lead guest arrives by train.
- evaluate-first-true-condition-for-hotel: Evaluate conditions a-f in priority order to determine the first true condition.

## Execution Checklist
1. **Check arrival method**: Confirm the lead guest arrives by train (condition b is true).
   - If true: Select **Hechuan Hotel**.
   - If false: Proceed to check other conditions.
2. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.
   - The meeting starts at 09:10, so condition a is false.
3. **Check condition c**: Booking covers at least three consecutive nights.
   - The lead guest is traveling for 5 nights, so condition c is true.
   - Select **Hechuan Hotel** (per condition c's rule).
4. **Check condition d**: Arrival at or after 22:00 on check-in date.
   - Arrival is at 23:10, so condition d is true.
   - However, condition c is already true, so it is not checked.
5. **Check condition e**: First visit to the destination city.
   - True, but condition c is already true, so it is not checked.
6. **Check condition f**: At least two people on the trip.
   - False (lead guest is alone).

## Cautions
- Ensure the arrival method and meeting time align with condition definitions.
- Prioritize condition b if train arrival is confirmed.
- If condition c is true (≥3 nights), select Hechuan Hotel regardless of other conditions.
- The default hotel (Qinglan Hotel) is used only when no conditions are true.