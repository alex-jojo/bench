# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to meeting times, transportation mode, stay duration, and arrival timing.

## Possible Strategies
Evaluate the conditions in order (a, b, c) to determine the first true condition. If none are true, use the default. The conditions relate to meeting times, transportation mode, stay duration, and arrival timing.

## Retrieved Lessons
- **HT-ht04-h06**: When condition a (meeting before 09:00) is true, the hotel is Hechuan. If a is false and b (train arrival) is true, the hotel is Yunbo. If a and b are false, and c (three nights) is true, the hotel is Qinglan.
- **HT-ht04-h15**: If a is true, the hotel is Songting. If a is false and c is true, the hotel is Qinglan.
- **HT-ht04-h16**: If a is true, the hotel is Songting. If a is false and b is false, and c is true, the hotel is Qinglan.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in. In this case, the meeting starts at 09:30, so **a is false**.
2. **Check condition b**: Lead guest arrives by train. The trip is by flight, so **b is false**.
3. **Check condition c**: Booking covers at least three nights. The stay is 3 nights, so **c is true**.
4. **Check condition d**: Arrival at or after 22:00 on check-in date. The arrival is at 19:30, so **d is false**.
5. **Check condition e**: First visit to the city. The lead guest is visiting for the first time, so **e is true**.
6. **Check condition f**: At least two people on the trip. Only the lead guest is traveling, so **f is false**.

Since **c is true**, the hotel is determined by condition c. According to HT-ht04-h06, if a and b are false and c is true, the hotel is **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in order and that all six facts are applied correctly.
- Avoid assumptions about hotel selection without explicit condition fulfillment.
- The correct hotel depends on the first true condition, and all six facts must be used exactly once across the three conditions.