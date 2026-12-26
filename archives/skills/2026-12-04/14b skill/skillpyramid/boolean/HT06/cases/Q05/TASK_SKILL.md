# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel based on the company's travel policy, considering arrival time, transportation type, and stay duration.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if arrival is after 22:00 on check-in date (d)
2. Verify final leg is train (b)
3. Confirm minimum 3-night stay (c)

## Retrieved Lessons
- HT-ht06-h11: Select Yunbo Hotel when arrival after 22:00 (d), train travel (b), and 3+ night stay (c) are all true.
- HT-ht06-h17: Select Qinglan Hotel when train travel (b) and ≥2 travelers (f) are true.
- HT-ht06-h03: Select Songting Hotel if first meeting starts before 09:00 (a = true).

## Execution Checklist
1. **Arrival Time Check**:
   - Confirm arrival time is 23:10 on check-in date (d = true).
   - This meets the 22:00 cutoff for condition d.

2. **Transportation Mode Check**:
   - Confirm final leg is intercity train (b = true).
   - This satisfies the train-based intercity leg condition.

3. **Stay Duration Check**:
   - Confirm 5 consecutive nights (c = true).
   - This meets the minimum 3-night stay requirement.

4. **Hotel Selection**:
   - Since d, b, and c are all true, select **Yunbo Hotel** based on HT-ht06-h11.
   - If any of these conditions were false, check for other combinations (e.g., b and f for Qinglan Hotel).

## Cautions
- Conditions must be evaluated in strict order: d → b → c.
- Default hotel (Qinglan) applies only when all three conditions (d, b, c) are false.
- Ensure accurate interpretation of arrival time relative to 22:00 cutoff.
- If multiple conditions apply, prioritize the first true condition in the evaluation order.

Current observations and environment feedback always override this skill.