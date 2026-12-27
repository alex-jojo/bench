# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating conditions related to arrival time, transportation type, and stay duration.

## Possible Strategies
Evaluate conditions a, b, c, d, e, f in order. If a condition is true, use the corresponding hotel. If none apply, use the default option based on remaining criteria.

## Retrieved Lessons
- HT-ht05-h03: If condition a (meeting before 09:00) is true, select Songting Hotel. However, in this case, a is false.
- HT-ht05-h11: If condition a is true, select Hechuan Hotel. Again, a is false here.
- HT-ht05-h13: If condition b (train arrival) and c (three-night stay) are true, select Qinglan Hotel. However, b is false here.
- HT-ht05-h01: When condition c (three-night stay) is true, the hotel is determined by c. Feedback rules out Qinglan Hotel, suggesting Hechuan Hotel is correct.

## Execution Checklist
1. Check if condition a (meeting before 09:00) is true. In this case, the meeting starts at 09:00, so a is false.
2. Check if condition b (train arrival) is true. The lead guest arrives by coach, so b is false.
3. Check if condition c (three-night stay) is true. The booking is for 3 consecutive nights, so c is true.
4. Since c is true, use the hotel associated with c. Feedback indicates that when c is true, the correct hotel is Hechuan Hotel.

## Cautions
- Ensure conditions are evaluated in order. Prioritize the first true condition.
- Verify all facts are used exactly once.
- Current observations and environment feedback always override this skill.