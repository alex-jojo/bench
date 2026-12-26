# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, considering meeting times, arrival methods, and group size.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d) and use the first true condition. If all are false, use the default. Conditions include meeting time, intercity transport type, booking duration, arrival time, first visit, and group size.

## Retrieved Lessons
- HT-ht05-h18: Prioritizes train arrivals when true.
- HT-ht05-h06: Uses meeting time and train arrival logic.
- HT-ht05-h15: Selects Songting Hotel when meeting is before 09:00 and train arrival is false.
- HT-ht05-h01: Uses arrival method and timing criteria.

## Execution Checklist
1. **Condition a**: Check if the meeting starts before 09:00 on the morning after check-in. The meeting is at 14:00, so this is false.
2. **Condition b**: Verify the lead guest's final intercity leg. The route is a flight, so this is false.
3. **Condition c**: Confirm the booking covers at least three consecutive nights. The trip is one night, so this is false.
4. **Condition d**: Compare arrival time with 22:00. Arrival is at 20:40, so this is false.
5. **Default**: All conditions are false, so use the default. The lead guest is visiting for the first time (e = true), and there are three travelers (f = true). Based on the default, Hechuan Hotel is selected as it aligns with the first visit and group size criteria.

## Cautions
- Ensure conditions are evaluated in order. If all are false, the default applies.
- Verify the exact criteria for each condition.
- The default is not explicitly defined but aligns with the first visit and group size factors.