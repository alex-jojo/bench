# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy conditions.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and select the first true condition. If none are true, use the default. Each condition maps to a specific hotel selection rule.

## Retrieved Lessons
- If the lead guest's final intercity leg is a train (b = true), the hotel is not Songting Hotel (HT-ht01-h17).
- If all three conditions (a, b, c) are false, the default is Qinglan Hotel (HT-ht01-h12).
- When a is true (meeting starts before 09:00 on the morning after check-in), the hotel is determined by a, but the correct answer may not be Hechuan Hotel (HT-ht01-h07).

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - If true, select the hotel determined by a.
   - If false, check condition b.
2. **Check Condition b**: Use the lead guest's final intercity leg (train) into the city.
   - If true, select the hotel determined by b.
   - If false, check condition c.
3. **Check Condition c**: Booking covers at least three consecutive nights.
   - If true, select the hotel determined by c.
   - If false, use the default.
4. **Default**: If all conditions are false, select Qinglan Hotel based on non-first-visit status and party size.

## Cautions
- Ensure the first true condition is evaluated in order (a, b, c).
- If the lead guest arrives by train (b = true), exclude Songting Hotel.
- Verify the meeting time and arrival time against the cutoffs (22:00 on check-in date).
- Current observations and environment feedback always override this skill.