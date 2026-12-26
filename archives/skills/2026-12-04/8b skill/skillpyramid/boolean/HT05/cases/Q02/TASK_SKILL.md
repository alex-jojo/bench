# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions and trip itinerary facts.

## Possible Strategies
1. Evaluate conditions a, b, c, d, e, f in order of priority.
2. Use the first true condition to determine the hotel.
3. If all conditions are false, use the default option.

## Retrieved Lessons
- When condition `b` (train as final intercity leg) is true, select **Yunbo Hotel** (confirmed by HT-ht05-h16).
- Condition `a` (meeting before 09:00) is false here (meeting starts at 09:30).
- Condition `e` (first visit) is false (lead guest has visited before).
- Condition `c` (three consecutive nights) is false (stay is one night).
- Condition `d` (arrival after 22:00) is false (arrival at 19:30).
- Condition `f` (multiple travelers) is false (only lead guest).

## Execution Checklist
1. **Check condition a**: Meeting starts at 09:30 (after 09:00) → **false**.
2. **Check condition b**: High-speed train as final leg → **true** (select **Yunbo Hotel**).
3. **Verify other conditions**: All other conditions (c, d, e, f) are false and do not override condition b.
4. **Select hotel**: **Yunbo Hotel** is the correct choice when condition `b` is true and other conditions are false.

## Cautions
- Conflicting skills exist for condition `a` (e.g., HT-ht05-h02 vs HT-ht05-h11), but these are irrelevant here since `a` is false.
- Prioritize condition `b` when true, as it directly maps to **Yunbo Hotel** in this scenario.
- Ensure arrival time (19:30) and meeting time (09:30) align with the cutoffs for conditions `d` and `a`, but these are not applicable here.

Current observations and environment feedback always override this skill.