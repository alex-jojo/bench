# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel selection based on the company's travel policy conditions (a-f) and the provided trip details.

## Possible Strategies
Evaluate conditions a-f in priority order, applying the first-matching rule from retrieved skills. If no conditions match, default to Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h19: When a (early meeting), b (train arrival), and d (late check-in) are all true, select Hechuan Hotel.
- HT-ht07-h10: When c (three+ nights) and d (late check-in) are true, select Hechuan Hotel.
- HT-ht07-h14: When b (train arrival) and f (group travel) are true, select Hechuan Hotel.

## Execution Checklist
1. Parse trip details to evaluate conditions a-f:
   - a: Meeting starts before 09:00 (true)
   - b: Final intercity leg is a train (true)
   - c: At least three consecutive nights (true)
   - d: Arrival at or after 22:00 (true)
   - e: First visit to the city (false)
   - f: At least two people (true)
2. Evaluate conditions in priority order:
   - Check if a, b, and d are all true → select Hechuan Hotel (HT-ht07-h19).
   - If not, check if c and d are true → select Hechuan Hotel (HT-ht07-h10).
   - If not, check if b and f are true → select Hechuan Hotel (HT-ht07-h14).
3. If none of the above apply, default to Qinglan Hotel.

## Cautions
- Ensure conditions are evaluated in the correct priority order.
- Verify that each of the six facts (a-f) is used exactly once across conditions or the default.
- If no conditions match, strictly fall back to Qinglan Hotel.

Current observations and environment feedback always override this skill.