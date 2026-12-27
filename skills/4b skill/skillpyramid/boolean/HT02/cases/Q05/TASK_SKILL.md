# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation, and meeting schedules.

## Possible Strategies
Evaluate the three conditions in order (a, b, d) to determine the hotel. If none are met, use the default. Conditions are: a (meeting time), b (transport type), and d (arrival time).

## Retrieved Lessons
- **HT-ht02-h01**: When condition a (meeting starts before 09:00) is true, the hotel is **Qinglan Hotel**.
- **HT-ht02-h06**: When condition b (train arrival) is true and d (arrival after 22:00) is true, the hotel is **Hechuan Hotel**.
- **HT-ht02-h17**: When the lead guest arrives by train (condition b is true), the correct hotel is **Hechuan Hotel**.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in. If true, select **Qinglan Hotel**.
2. **Check condition b**: Final intercity leg is a train. If true, select **Hechuan Hotel**.
3. **Check condition d**: Arrival at or after 22:00 on check-in date. If true, select **Hechuan Hotel**.
4. **Default**: If none of the above conditions are met, select **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in order (a, b, d).
- Use the default only if all three conditions are false.
- The lead guest's first visit (e) and number of travelers (f) are not directly used in this policy but may influence other conditions.