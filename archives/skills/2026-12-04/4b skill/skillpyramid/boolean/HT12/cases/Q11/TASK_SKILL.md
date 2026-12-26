# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation mode, meeting times, and group size.

## Possible Strategies
Evaluate the six conditions (a, b, c, d, e, f) in order. The first true condition determines the hotel. If none are true, use the default hotel selection.

## Retrieved Lessons
- HT-ht12-h09: Hechuan Hotel when condition a (meeting before 09:00) is true.
- HT-ht12-h19: Songting Hotel when conditions d (arrival after 22:00) and c (three-night stay) are true.
- HT-ht12-h15: Songting Hotel when condition b (train arrival) is true.
- HT-ht12-h01: Songting Hotel when condition a is true.
- HT-ht12-h04: Qinglan Hotel when condition a is true.

## Execution Checklist
1. **Condition a**: Check if the meeting starts before 09:00 on the morning after check-in. The meeting starts at 09:30, so this is false.
2. **Condition b**: Check if the final intercity leg is a train. The final leg is a flight, so this is false.
3. **Condition c**: Check if the stay covers at least three nights. The stay is one night, so this is false.
4. **Condition d**: Check if arrival is at or after 22:00. The arrival is at 19:30, so this is false.
5. **Condition e**: Check if it's the lead guest's first visit. This is true.
6. **Condition f**: Check if at least two people are on the trip. Only the lead guest is traveling, so this is false.

Since condition e is the first true condition, the hotel selection is based on this. However, none of the retrieved skills directly map to condition e. The default hotel is used when no conditions are true, but since condition e is true, the default is not applicable. The correct hotel selection in this scenario is **Qinglan Hotel** based on the default fallback.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).
- If no conditions apply, the default hotel selection must be based on available criteria not specified in the problem.
- Verify that the default hotel is among the allowed options (Songting, Yunbo, Hechuan, Qinglan).