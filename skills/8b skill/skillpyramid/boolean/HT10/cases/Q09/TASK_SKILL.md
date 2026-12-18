# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a, b, c in order. If all are false, apply the default selection.

## Possible Strategies
1. Evaluate conditions a, b, c in order (a → b → c).
2. Use the first true condition to select the corresponding hotel.
3. If all conditions are false, apply the default selection based on the lead guest's first visit and arrival details.

## Retrieved Lessons
- **Condition a (early meeting)**: If true, prioritize train intercity leg (b = true) for Yunbo Hotel; otherwise, default to Hechuan Hotel.
- **Condition b (train arrival)**: Overrides other conditions if true, but not applicable here (flight used).
- **Condition c (three consecutive nights)**: Selects Qinglan Hotel if true, but not applicable here (one-night stay).
- **Default logic**: When all a, b, c are false, prioritize hotels based on first visit (e = true) and arrival time (d = false).

## Execution Checklist
- **Check condition a**: Meeting starts at 09:30 (after 09:00) → **false**.
- **Check condition b**: Flight into city → **false** (train required for b = true).
- **Check condition c**: One-night stay → **false**.
- **Check conditions d and e**: Arrival at 19:30 (d = false), first visit (e = true).
- **Apply default logic**: Since all a, b, c are false, use default selection for first-time visitors (e = true). Exclude Hechuan Hotel (as per HT-ht10-h15) and avoid Qinglan Hotel (due to c = false). Final selection: **Hechuan Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c).
- Verify that the default is used only when all conditions are false.
- Account for the lead guest's first visit (e) and single traveler status (f).