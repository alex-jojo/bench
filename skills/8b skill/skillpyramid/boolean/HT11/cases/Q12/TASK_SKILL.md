# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel required by the company's travel policy based on the trip itinerary and condition evaluation.

## Possible Strategies
Evaluate conditions a, b, c in order. If all are false, use the default option. The default is determined by the remaining conditions not covered by a, b, c.

## Retrieved Lessons
- When condition `a` (meeting before 09:00) is true, select **Yunbo Hotel** (from HT-ht11-h09).
- When condition `d` (arrival at or after 22:00) is true and conditions a, b, c are false, select **Qinglan Hotel** (from HT-ht11-h02).
- When conditions `b` (train arrival) and `c` (three-night stay) are true, select **Hechuan Hotel** (from HT-ht11-h06).
- When conditions a, b, c are false, default to the hotel not covered by these conditions.

## Execution Checklist
1. **Check condition `a`**: The first meeting starts at 09:30, which is after 09:00 → **False**.
2. **Check condition `b`**: The lead guest arrived via flight (not train) → **False**.
3. **Check condition `c`**: The stay is for one night (not three consecutive nights) → **False**.
4. **Evaluate default**: Since all conditions are false, default to the hotel not covered by a, b, c. The lead guest's first visit (e = true) and single traveler (f = false) suggest the default is **Qinglan Hotel** (as it is the only hotel not explicitly tied to a, b, c).

## Cautions
- Ensure conditions are evaluated in order (a → b → c).
- The default applies only when all conditions are false.
- The default selection is based on implicit criteria (e.g., first visit) not explicitly defined in the task structure.