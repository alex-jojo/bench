# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the lead guest's trip conditions, including arrival method, meeting time, and visit status.

## Possible Strategies
Evaluate conditions a, b, c in order. If a is true, use e and b to determine the hotel. If a is false, check b (train arrival) and c (3+ nights). If none apply, default to the default option.

## Retrieved Lessons
- HT-ht05-h09: When a is true, the hotel is not "Qinglan Hotel".
- HT-ht05-h13: When b is true (train) and c is true (3+ nights), the hotel is "Qinglan Hotel".
- HT-ht05-h11: When a is true and f is false (single traveler), the hotel is "Hechuan Hotel".

## Execution Checklist
1. Check if a (meeting before 09:00) is true. In this case, the meeting is at 08:20, so a is true.
2. Evaluate e (first visit) and b (train arrival). The lead guest has visited before (e is false), and arrival is by train (b is true).
3. Since a is true, the hotel is determined by a. However, feedback rules out "Qinglan Hotel".
4. Check if other conditions (b or c) apply. b is true (train), but a is the first true condition.
5. Given a is true and e is false, the correct hotel is "Hechuan Hotel".

## Cautions
- Ensure conditions are evaluated in order.
- Verify arrival time and transport type for condition d.
- Confirm that the lead guest's visit status (e) and group size (f) are correctly applied.
- Current observations and environment feedback always override this skill.