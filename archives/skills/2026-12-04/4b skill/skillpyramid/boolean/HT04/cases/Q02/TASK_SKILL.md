# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to meeting time, travel mode, stay duration, and arrival timing.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If the first true condition is met, select the corresponding hotel. If all conditions are false, use the default. Conditions include:
- **a**: Meeting starts before 09:00 on the day after check-in.
- **b**: Arrival by train (not bus, flight, or car).
- **c**: Booking covers at least three consecutive nights.
- **Default**: Apply if none of the above conditions are met.

## Retrieved Lessons
- **Condition a (meeting time)**: If true, the hotel is **Hechuan Hotel** (HT-ht04-h06). This applies when the meeting starts before 09:00.
- **Condition b (train arrival)**: If true, the hotel is **Yunbo Hotel** (HT-ht04-h04). This applies when the lead guest arrives by train.
- **Condition c (three nights)**: If true, the hotel is **Qinglan Hotel** (HT-ht04-h06). This applies when the stay is for three nights.
- **Default (arrival after 22:00)**: If the arrival is at or after 22:00, the hotel is **Songting Hotel** (HT-ht04-h05).

## Execution Checklist
1. **Check condition a**: If the meeting starts strictly before 09:00 on the day after check-in, select **Hechuan Hotel**.
2. **Check condition b**: If the lead guest arrives by train (not bus, flight, or car), select **Yunbo Hotel**.
3. **Check condition c**: If the stay covers at least three consecutive nights, select **Qinglan Hotel**.
4. **Default**: If none of the above conditions are met, select **Songting Hotel** based on arrival timing.

## Cautions
- Ensure conditions are evaluated in order (a → b → c → default).
- Conflicting facts (e.g., multiple conditions being true) require rechecking the problem's structure.
- The lead guest's first visit (e = true) and group size (f = true) are relevant but do not override the first true condition.
- Always verify that the selected hotel aligns with the specific facts provided in the task.