# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, meeting time, and trip duration.

## Possible Strategies
1. Check if the lead guest's meeting starts before 09:00 on the morning after check-in (condition a).
2. Check if the lead guest arrives by train (condition b).
3. Check if the booking covers at least three consecutive nights (condition c).
4. Check if the hotel arrival is at or after 22:00 on the check-in date (condition d).
5. Check if this is the lead guest's first visit to the destination city (condition e).
6. Check if at least two people are on the trip (condition f).

## Retrieved Lessons
- HT-ht03-h10: Selects Songting Hotel when the lead guest arrives by train (condition b) and the arrival is after 22:00 on the check-in date (condition d).
- HT-ht03-h17: Evaluates conditions to determine the appropriate hotel, delegating to the train-arrival-songting-selection skill when condition b is true.
- HT-ht03-h16: Selects Hechuan Hotel when the lead guest's first meeting after check-in starts at 08:59 (condition a is true).
- HT-ht03-h07: Selects the hotel based on the lead guest's train arrival (condition b) or meeting start time (condition a) as the first true condition.

## Execution Checklist
1. Evaluate condition a: Check if the meeting starts before 09:00 on the morning after check-in. If true, select Hechuan Hotel.
2. Evaluate condition b: Check if the lead guest arrives by train. If true, delegate to train-arrival-songting-selection.
3. Evaluate condition c: Check if the booking covers at least three consecutive nights. If true, proceed to condition d.
4. Evaluate condition d: Check if the hotel arrival is at or after 22:00 on the check-in date. If true, select Songting Hotel.
5. If none of the conditions are met, use the default: select Hechuan Hotel.

## Cautions
- Ensure all conditions are evaluated in order. The first true condition determines the hotel.
- If the lead guest arrives by flight, condition b is false, so delegate to condition d.
- The default is used when none of the conditions are met, which is Hechuan Hotel.
- Current observations and environment feedback always override this skill.