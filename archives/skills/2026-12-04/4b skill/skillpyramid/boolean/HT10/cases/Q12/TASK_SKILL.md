# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to arrival method, meeting time, and booking duration.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d, e, f) to determine the applicable rule. The first true condition dictates the hotel selection. If all conditions are false, use the default.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** If true, the hotel is **Songting Hotel** (HT-ht10-h06).
- **Condition b (train arrival):** If true, the hotel is **Yunbo Hotel** (HT-ht10-h03).
- **Condition c (3+ nights):** If true, the hotel is **Hechuan Hotel** (HT-ht10-h03).
- **Condition d (arrival after 22:00):** If true, the hotel is **Hechuan Hotel** (HT-ht10-h19).
- **Default (no conditions met):** The hotel is determined by the remaining facts (d, e, f) (HT-ht10-h13).

## Execution Checklist
1. **Check condition a:** If the meeting starts strictly before 09:00 on the morning after check-in, select **Songting Hotel**.
2. **Check condition b:** If the lead guest arrives by train, select **Yunbo Hotel**.
3. **Check condition c:** If the booking covers at least three consecutive nights, select **Hechuan Hotel**.
4. **Check condition d:** If the hotel arrival is at or after 22:00, select **Hechuan Hotel**.
5. **Default:** If none of the above conditions are met, use the default based on the remaining facts (d, e, f).

## Cautions
- Ensure conditions are evaluated in order. Conflicting rules from retrieved skills require prioritization based on the first true condition.
- Verify that the lead guest's arrival method (coach, train, etc.) and meeting time align with the conditions.
- The correct hotel is determined by the first true condition, not by the default. Always check the order of evaluation.