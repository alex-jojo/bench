# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy conditions, evaluating a, b, c in sequence and applying the first true condition.

## Possible Strategies
1. **Condition a**: Check if the meeting starts before 09:00 on the morning after check-in. If true, select Songting Hotel.
2. **Condition b**: Verify if the lead guest arrives by train (not bus, flight, or car). If true, select Songting Hotel.
3. **Condition c**: Confirm the booking covers at least three consecutive nights. If true, select Songting Hotel.
4. **Default**: If none of the above apply, select the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht12-h12**: Use Songting Hotel if condition a is true (meeting before 09:00).
- **HT-ht12-h15**: Use Songting Hotel if condition b is true (arrival by train).
- **HT-ht12-h19**: Use Songting Hotel if conditions d (arrival after 22:00) and c (three-night stay) are true.

## Execution Checklist
1. **Check Meeting Time**: Confirm the first meeting after check-in starts at 08:20 (before 09:00) → Condition a is true.
2. **Verify Transport Type**: Lead guest arrives by train → Condition b is true.
3. **Confirm Stay Duration**: Trip is for 2 nights → Condition c is false.
4. **Apply First True Condition**: Condition a is true → Select Songting Hotel.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).
- Ensure all facts match the current trip details (e.g., first visit status, transport type).
- If conditions are ambiguous or conflicting, prioritize the first true condition.
Current observations and environment feedback always override this skill.