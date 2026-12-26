# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip based on the company's travel policy, evaluating conditions related to meeting times, arrival methods, and trip duration.

## Possible Strategies
Evaluate conditions in the specified order: 
1. Check if meeting starts before 09:00 (a), booking covers 3+ nights (c), and group size ≥2 (f) are all true.
2. Check if arrival is by train (b) and after 22:00 (d) are both true.
3. Check if this is the lead guest's first visit (e).
If none of these conditions are met, default to Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h19: Hechuan Hotel is selected when arrival is by train (b = true), arrival after 22:00 (d = true), and meeting before 09:00 (a = true).
- HT-ht07-h10: Hechuan Hotel is selected when booking covers 3+ nights (c = true) and arrival after 22:00 (d = true).
- HT-ht07-h14: Hechuan Hotel is selected when arrival is by train (b = true) and group size ≥2 (f = true).

## Execution Checklist
1. Verify meeting time (a): Is the first meeting on the day after check-in before 09:00? (True in this case: 08:59)
2. Verify booking duration (c): Does the booking cover at least 3 consecutive nights? (True: 3 nights)
3. Verify group size (f): Are at least two people traveling? (True: 2 people)
4. If all of a, c, and f are true, select **Songting Hotel** (based on HT-ht07-h14's prioritization of condition a).
5. If not, check if arrival is by train (b) and after 22:00 (d) are both true. (False: arrival is by coach, not train)
6. If not, check if this is the lead guest's first visit (e). (False: guest has visited before)
7. If none of the above conditions are met, default to **Qinglan Hotel**.

## Cautions
- Ensure arrival method is correctly classified (coach ≠ train).
- Confirm meeting time is strictly before 09:00 (e.g., 08:59 is valid, 09:00 is not).
- Verify check-in timing against 22:00 cutoff (arrival at 21:59 is before 22:00, so d = false).

Current observations and environment feedback always override this skill.