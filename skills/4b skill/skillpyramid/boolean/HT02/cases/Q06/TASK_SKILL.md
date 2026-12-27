# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering arrival time, transportation type, meeting schedules, and stay duration.

## Possible Strategies
1. **Check Condition a**: If the meeting starts before 09:00 on the morning after check-in, select Qinglan Hotel.
2. **Check Condition b**: If the lead guest arrives by train (not bus, flight, or car), and arrival is after 22:00, select Hechuan Hotel.
3. **Check Condition c**: If the booking covers at least three consecutive nights, apply additional criteria.
4. **Check Condition d**: If arrival is after 22:00 on the check-in date, prioritize this over earlier conditions.
5. **Default**: If none of the conditions apply, select the hotel not ruled out by the conditions.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Select Qinglan Hotel (HT-ht02-h01, HT-ht02-h19).
- **Condition b (train arrival after 22:00)**: Select Hechuan Hotel (HT-ht02-h06, HT-ht02-h17).
- **Condition d (arrival after 22:00)**: Prioritize this over earlier conditions (HT-ht02-h06).
- **Incorrect label elimination**: If a label is ruled out by the conditions, it is not the correct choice (HT-ht02-h11).

## Execution Checklist
1. **Check Meeting Time**: Verify if the meeting starts before 09:00 on the morning after check-in. If true, select Qinglan Hotel.
2. **Check Transportation Type**: Confirm if the lead guest arrives by train (not bus, flight, or car). If true, check arrival time.
3. **Check Arrival Time**: If arrival is after 22:00, select Hechuan Hotel.
4. **Check Stay Duration**: If the booking covers at least three nights, apply additional criteria.
5. **Default**: If none of the conditions apply, select the hotel not ruled out by the conditions.

## Cautions
- Conditions must be evaluated in strict order. If a condition is true, subsequent conditions are ignored.
- Ensure all facts (e.g., first visit, number of guests) are correctly applied.
- Override any conflicting examples based on the current scenario's specific facts.
- If the lead guest has visited the city before (condition e is false), this affects the selection process.
- If the trip has only two people (condition f is true), this may influence the hotel choice based on company policy.

Current observations and environment feedback always override this skill.