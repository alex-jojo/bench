# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions related to meeting times, intercity transport, stay duration, arrival time, first visit status, and group size.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check if any of the first three conditions (a, b, c) are true. If any are true, select the corresponding hotel.
2. **Default Policy**: If all three conditions are false, apply the default policy based on remaining factors like arrival time and group size.

## Retrieved Lessons
- **Condition b (Train Travel)**: If the lead guest's final intercity leg is a train, select Hechuan Hotel (HT-ht07-h14). 
- **Condition a (Meeting Time)**: If the meeting starts strictly before 09:00 on the day after check-in, avoid Qinglan Hotel (HT-ht07-h18). 
- **Condition c (Stay Duration)**: If the booking covers at least three consecutive nights, consider Yunbo Hotel (HT-ht07-h10). 
- **Group Size (f)**: If at least two people are on the trip, prioritize hotels that accommodate groups.

## Execution Checklist
1. **Check Meeting Time (a)**: The first meeting is at 14:00 (after 09:00), so **a is false**.
2. **Check Intercity Transport (b)**: The lead guest's final leg is a flight, not a train, so **b is false**.
3. **Check Stay Duration (c)**: The trip covers one night, so **c is false**.
4. **Check Arrival Time (d)**: Arrival is at 20:40 (before 22:00), so **d is false**.
5. **Check First Visit (e)**: The lead guest has visited before, so **e is false**.
6. **Check Group Size (f)**: Three travelers, so **f is true**.

Since all three primary conditions (a, b, c) are false, apply the default policy. The default considers group size (f = true) and arrival time (d = false). Based on the retrieved lessons, **Hechuan Hotel** is the most appropriate choice when train travel (b) is not applicable, and group size is a factor.

## Cautions
- The default policy relies on unlisted factors (e.g., group size). Avoid assumptions about conditions not explicitly evaluated.
- If additional observations are available, re-evaluate the conditions in order of priority (a → b → c).