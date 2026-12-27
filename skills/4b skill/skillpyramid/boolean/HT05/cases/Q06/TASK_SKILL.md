# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions, considering the trip itinerary and arrival details.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and apply the first true condition. If none are true, use the default determined by the remaining conditions (d, e, f).

## Retrieved Lessons
- HT-ht05-h18: When the lead guest is visiting for the first time (e) and there are multiple travelers (f), the hotel is Hechuan Hotel.
- HT-ht05-h01: If the booking covers three nights (c) and the arrival is after 22:00 (d), the hotel is Hechuan Hotel.
- HT-ht05-h11: When the meeting is before 09:00 (a) and the lead guest is alone (f), the hotel is Hechuan Hotel.
- HT-ht05-h13: When the final intercity leg is a train (b) and the stay is for three nights (c), the hotel is Qinglan Hotel.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in. (False in this case)
2. **Check Condition b**: Final intercity leg is a train. (False, as it's a flight)
3. **Check Condition c**: Booking covers at least three nights. (False, as it's one night)
4. **Check Condition d**: Arrival after 22:00. (False, as arrival is at 20:40)
5. **Check Condition e**: First visit to the city. (True)
6. **Check Condition f**: At least two travelers. (True, 3 travelers)

Since conditions a, b, c are false, use the default determined by e and f. The lead guest is visiting for the first time (e) and there are three travelers (f), which aligns with the scenario in HT-ht05-h18. Therefore, the correct hotel is Hechuan Hotel.

## Cautions
- Ensure all conditions are evaluated in order. The default is used only when none of the conditions are met.
- Verify that the lead guest's first visit and party size are correctly applied.
- The default is determined by the remaining conditions (e, f) when a, b, c are false.