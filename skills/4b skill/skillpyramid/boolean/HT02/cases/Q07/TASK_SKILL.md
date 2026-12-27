# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy conditions.

## Possible Strategies
Evaluate the six conditions in order of priority (a, b, c, d, e, f). The first true condition dictates the hotel selection; if none are true, the default is used.

## Retrieved Lessons
- **HT-ht02-h01**: If condition **a** (meeting starts before 09:00 on the morning after check-in) is true, the hotel is **Qinglan Hotel**.
- **HT-ht02-h02**: If condition **a** is true, the hotel is **Songting Hotel**.
- **HT-ht02-h06**: If the lead guest arrives by train (condition **b** is true) and arrives after 22:00 (condition **d** is true), the hotel is **Hechuan Hotel**.
- **HT-ht02-h08**: If all three conditions (a, b, c) are false, the default is determined by the least restrictive fact (e.g., group size or arrival time).

## Execution Checklist
1. **Check condition a**: If the meeting starts strictly before 09:00 on the day after check-in (**a = true**), select **Songting Hotel** (based on HT-ht02-h02).
2. **Check condition b**: If the lead guest arrives by train (condition **b = true**), select **Hechuan Hotel** (based on HT-ht02-h06).
3. **Check condition c**: If the booking covers at least three consecutive nights (**c = true**), proceed to the next condition.
4. **Check condition d**: If the hotel arrival is at or after 22:00 on the check-in date (**d = true**), select **Hechuan Hotel**.
5. **Check condition e**: If this is the lead guest's first visit to the destination city (**e = true**), select **Yunbo Hotel**.
6. **Check condition f**: If there are at least two travelers (**f = true**), use the default (**Songting Hotel**).

## Cautions
- Ensure conditions are evaluated in strict order. Prioritize condition **a** over other conditions even if multiple apply.
- If conflicting skills exist (e.g., HT-ht02-h01 and HT-ht02-h02 for condition **a**), prioritize the most recent or context-specific skill.
- The default (**Songting Hotel**) is used when all conditions are false, but verify alignment with the system’s default logic.