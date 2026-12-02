# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip when the lead guest arrives by train, considering arrival time, meeting schedule, and trip details.

## Possible Strategies
Evaluate the conditions in order (a, b, c). If the lead guest arrives by train (b is true), use the train-specific rules. If all conditions are false, default to Qinglan Hotel.

## Retrieved Lessons
- HT-ht01-h17: When the lead guest's final intercity leg is a train (b is true), the hotel is not Songting Hotel.
- HT-ht01-h12: If all conditions (a, b, c) are false, default to Qinglan Hotel.
- HT-ht01-h08: Meeting time (a) affects condition evaluation, but in this case, a is false.

## Execution Checklist
1. **Check condition b**: The lead guest arrives by train (true).
2. **Check arrival time**: Arrival is at 22:00 on the check-in date (d is true).
3. **Apply train-specific rule**: If arrival is at or after 22:00 (d is true), select Qinglan Hotel.
4. **Verify other conditions**: Since b is true, no need to check a, c, or d further.
5. **Ensure hotel is within budget and available**: All four hotels are available and within budget.

## Cautions
- Ensure the lead guest's first visit status (e) and party size (f) are correctly evaluated.
- Avoid assuming hotel choices not explicitly stated in the conditions.
- If arrival is exactly at 22:00, it is considered as meeting the cutoff time (d is true), so Qinglan Hotel is selected.
- Current observations and environment feedback always override this skill.