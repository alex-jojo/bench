# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business travel policy conditions to select the appropriate contract hotel from four options, prioritizing conditions a > c > d with a default fallback.

## Possible Strategies
1. Evaluate condition a first using the shared evaluation skill
2. If a is false, check condition c (3+ consecutive nights)
3. If c is true, select Hechuan Hotel
4. If c is false, check condition d (arrival ≥22:00)
5. If d is true, select Hechuan Hotel (as per HT-ht08-h10)
6. If all conditions are false, use the default hotel selection

## Retrieved Lessons
- HT-ht08-h10: Hechuan Hotel selection for 3+ nights with late-night arrival
- HT-ht08-h16: Qinglan Hotel for train arrivals with late-night check-in and early meeting
- evaluate-condition-a-check: Meeting time evaluation for condition a

## Execution Checklist
1. [reuse skill: evaluate-condition-a-check] to determine if meeting starts before 09:00
2. If condition a is true (meeting before 09:00), apply hotel selection logic for condition a
3. If condition a is false, verify if booking covers 3+ consecutive nights (condition c)
4. If condition c is true, select Hechuan Hotel
5. If condition c is false, check if arrival is at or after 22:00 on check-in date (condition d)
6. If condition d is true, select Hechuan Hotel
7. If all conditions are false, use the default hotel selection

## Cautions
- Arrival mode (coach vs train) affects condition b which may influence hotel selection
- Meeting time precision (09:00 is not strictly before)
- First visit status (e) may impact other conditions not currently evaluated

Current observations and environment feedback always override this skill.