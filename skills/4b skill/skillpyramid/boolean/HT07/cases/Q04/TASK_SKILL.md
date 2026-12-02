# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to arrival time, transportation method, and meeting schedules.

## Possible Strategies
Evaluate the conditions in the order specified by the task structure. The first true condition determines the hotel. If none are true, use the default. The conditions include:
- a: Meeting starts before 09:00 on the morning after check-in.
- b: Use the lead guest's final intercity leg (true for train).
- c: Booking covers at least three consecutive nights.
- d: Hotel arrival at or after 22:00 on the check-in date.
- e: First visit to the destination city.
- f: At least two people on the trip.

## Retrieved Lessons
- If condition **b** (train) is true and **d** (arrival after 22:00) is true, the hotel is **Hechuan Hotel**.
- If condition **a** (meeting before 09:00) is true, the hotel is **Songting Hotel**.
- If the lead guest has visited the city before (e is false) and the stay is for one night (c is false), the hotel is determined by the default.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in. If true, select **Songting Hotel**.
2. **Check condition b**: Final intercity leg is a train. If true, check if arrival is after 22:00 (d). If true, select **Hechuan Hotel**.
3. **Check condition c**: Booking covers at least three nights. If true, select **Hechuan Hotel**.
4. **Check condition d**: Arrival after 22:00. If true, select **Hechuan Hotel**.
5. **Check condition e**: First visit to the city. If false, proceed to other conditions.
6. **Check condition f**: At least two people. If false, proceed to other conditions.
7. If none of the above conditions are true, select the default hotel (**Hechuan Hotel** based on retrieved lessons).

## Cautions
- Ensure the conditions are evaluated in the correct order.
- The default selection may vary based on the specific scenario not covered by the conditions.
- The hotel selection is based on the provided conditions and retrieved lessons, which may not cover all edge cases.