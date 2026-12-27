# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation method, meeting schedule, and group size.

## Possible Strategies
Evaluate the three conditions in order. If any condition is true, select the corresponding hotel. If all three conditions are false, use the default hotel selection rule.

## Retrieved Lessons
- HT-ht10-h15: When the hotel arrival is at or after 22:00 on the check-in date (condition d is true), the contract hotel is not Hechuan Hotel.
- HT-ht10-h07: If the booking covers three consecutive nights (condition c is true), select Qinglan Hotel.
- HT-ht10-h18: When a meeting is scheduled strictly before 09:00 on the morning after check-in (condition a is true), select Yunbo Hotel.
- HT-ht10-h08: If condition a is true, the contract hotel is Qinglan Hotel.

## Execution Checklist
1. **Check arrival time against 22:00**: The hotel arrival is at 20:40, which is before 22:00 (condition d is false).
2. **Determine transportation method**: The lead guest's intercity leg is a flight (condition b is false).
3. **Verify meeting time**: The first meeting is at 14:00, which is after 09:00 (condition a is false).
4. **Confirm group size**: The party has three travelers (condition f is true).
5. **Apply default rule**: Since all three conditions (a, b, c) are false, the default hotel is used.

## Cautions
- Ensure all conditions are evaluated in order. Default selection may require additional context not covered by the conditions.
- The default hotel is not explicitly defined in the conditions but is determined by the remaining facts (d, e, f).
- In scenarios where the default is used, the correct hotel is not determined by any of the conditions and must be selected based on the remaining facts.