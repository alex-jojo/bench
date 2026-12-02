# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions for business trips.

## Possible Strategies
Evaluate conditions in priority order (a > d > e > c > b > f) to identify the first true condition, then map it to the corresponding hotel option.

## Retrieved Lessons
- HT-ht01-h13: Select Qinglan Hotel when condition d (arrival ≥22:00) is the first true condition.
- HT-ht01-h10: Select Hechuan Hotel when condition d is the first true condition (conflicting with HT-ht01-h13).
- HT-ht01-h20: Select Hechuan Hotel when condition d is the first true condition and e (first visit) is also true.
- evaluate-conditions-for-hotel-selection: Conditions are evaluated in priority order a > d > e > c > b > f.

## Execution Checklist
1. Parse trip details to identify applicable facts (a-f):
   - a: Meeting starts before 09:00 on the morning after check-in (false)
   - d: Arrival at or after 22:00 on check-in date (true)
   - e: First visit to the destination (true)
   - c: At least three consecutive nights (true)
   - b: Lead guest's final intercity leg is a train (false)
   - f: At least two people on the trip (true)
2. Evaluate conditions in priority order (a > d > e > c > b > f):
   - a is false
   - d is true (first true condition)
3. Check for additional conditions that may influence hotel selection:
   - e is also true (first visit)
4. Map to hotel based on the first true condition and any additional context:
   - If d is first true and e is true, select Hechuan Hotel (HT-ht01-h20)
   - If d is first true and e is false, select Qinglan Hotel (HT-ht01-h13)

## Cautions
- Conflicting hotel mappings for condition d require additional contextual analysis (e.g., checking if e is also true).
- Ensure arrival time is interpreted correctly (22:00 is cutoff for condition d).
- Verify that the lead guest's travel method (intercity coach) affects condition b (false in this case).

Current observations and environment feedback always override this skill.