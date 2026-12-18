# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions and lead guest details.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (intercity leg), c (stay duration)
2. Use the first true condition to determine the hotel
3. If all conditions are false, use the default option

## Retrieved Lessons
- When the lead guest's final intercity leg is a train (condition b = true), select **Hechuan Hotel** (confirmed by HT-ht07-h14)
- When the lead guest's intercity leg is a high-speed train (condition b = true), the required hotel is **Songting Hotel** (confirmed by HT-ht07-h06)
- If the stay is three consecutive nights (condition c = true) and the lead guest has visited the city before (condition e = false), the correct hotel is determined by condition c
- If the first meeting starts strictly before 09:00 on the morning after check-in (condition a = true), the required hotel is not Qinglan Hotel (confirmed by HT-ht07-h18)

## Execution Checklist
1. Check if the first meeting starts strictly before 09:00 on the morning after check-in (condition a):
   - If true, select the hotel associated with condition a
   - If false, proceed to condition b
2. Check if the lead guest's final intercity leg is a train (condition b):
   - If true, select **Hechuan Hotel** (confirmed by HT-ht07-h14)
   - If false, proceed to condition c
3. Check if the booking covers at least three consecutive nights (condition c):
   - If true, select the hotel associated with condition c
   - If false, use the default option
4. If all conditions are false, use the default hotel

## Cautions
- Conflicting condition mappings exist; prioritize condition evaluation order over direct matches
- The lead guest is traveling alone (condition f = false), so it does not affect the selection
- The arrival time (21:15) is before 22:00, so condition d is false
- The first meeting starts at 09:10, so condition a is false
- The stay is 5 consecutive nights, so condition c is true
- The lead guest is visiting the city for the first time, so condition e is true

Current observations and environment feedback always override this skill.