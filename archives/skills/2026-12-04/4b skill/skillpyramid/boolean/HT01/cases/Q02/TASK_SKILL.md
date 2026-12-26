# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's trip details, including arrival method, meeting time, stay duration, and first-time visit status.

## Possible Strategies
Evaluate the six facts in order of conditions a, b, c, and default. The first true condition determines the hotel. If none are true, use the default. Key conditions include:
- **a**: Meeting starts before 09:00 on the morning after check-in.
- **b**: Final intercity leg is a train (not coach, flight, or car).
- **c**: Booking covers at least three consecutive nights.
- **d**: Arrival at or after 22:00 on the check-in date.
- **e**: First-time visit to the destination.
- **f**: At least two travelers.

## Retrieved Lessons
- **HT-ht01-h08**: When **a** is true (meeting before 09:00), the hotel is not Hechuan.
- **HT-ht01-h07**: When **a** is true (meeting before 09:00), the hotel is Songting.
- **HT-ht01-h15**: When **c** is true (three nights), the hotel is Hechuan.
- **HT-ht01-h12**: When all conditions are false, the default is Qinglan.
- **HT-ht01-h17**: When **b** is true (train arrival), the hotel is not Songting.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 (true in this case).
   - **a is true**, so use the hotel determined by **a**.
2. **Check condition b**: Final intercity leg is a train (false, as it's a coach).
   - **b is false**, so skip.
3. **Check condition c**: Booking covers three nights (true).
   - **c is true**, but **a** is already true, so **a** takes precedence.
4. **Check condition d**: Arrival at or after 22:00 (true).
   - **d is true**, but **a** is already true, so **a** takes precedence.
5. **Check condition e**: First-time visit (true).
   - **e is true**, but **a** is already true, so **a** takes precedence.
6. **Check condition f**: At least two travelers (true).
   - **f is true**, but **a** is already true, so **a** takes precedence.

## Cautions
- Always evaluate conditions in order: **a**, **b**, **c**, then default.
- If **a** is true, prioritize the hotel determined by **a** (Songting in this case).
- If **a** is false, evaluate **b** (train arrival), then **c** (three nights), and finally use the default.
- Verify that the first true condition aligns with the correct hotel based on retrieved examples.
- Current observations and environment feedback always override this skill.