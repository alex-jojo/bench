# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to arrival time, meeting schedule, and travel method.

## Possible Strategies
Evaluate the conditions in order (a, b, c, d) to determine the applicable hotel rule. Condition c (three consecutive nights) is true here, so the hotel is selected based on that.

## Retrieved Lessons
- **HT-ht10-h07**: If the booking covers three consecutive nights (condition c is true), select Qinglan Hotel.
- **HT-ht10-h18**: When a meeting is scheduled before 09:00 (condition a is true), select Yunbo Hotel.
- **HT-ht10-h17**: If the lead guest arrives by train (condition b is true), select Yunbo Hotel.

## Execution Checklist
1. **Check arrival time**: The lead guest arrives at 19:30 on the check-in date (before 22:00), so condition d is false.
2. **Check meeting time**: The first meeting is at 09:30, which is after 09:00, so condition a is false.
3. **Check travel method**: The intercity leg is a flight, so condition b is false.
4. **Check stay duration**: The stay is for three consecutive nights, so condition c is true.
5. **Check first visit**: The lead guest is visiting the city for the first time (condition e is true).
6. **Check number of travelers**: Only the lead guest is traveling (condition f is false).

## Cautions
- Ensure conditions are evaluated in order. Flight-based travel disqualifies condition b.
- Arrival time must be checked against 22:00 cutoff.
- If condition c is true, select Qinglan Hotel as per HT-ht10-h07.
- If condition a or b is true, select Yunbo Hotel as per HT-ht10-h18.
- Current observations and environment feedback always override this skill.