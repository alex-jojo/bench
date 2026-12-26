# Hotel Selection Based on Business Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, using a predefined sequence of conditions.

## Possible Strategies
Evaluate conditions in the order [a, e AND d, b, c, default], selecting the first true condition's associated hotel. Use retrieved skills to map conditions to hotels.

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel-selection**: Evaluates conditions in order to identify the first true condition.
- **HT-ht09-h20**: Selects Hechuan Hotel when condition d (arrival after 22:00) is the first true condition.
- **HT-ht09-h12**: Selects Yunbo Hotel when condition b (train arrival) and e (first visit) are true.
- **HT-ht09-h09**: Selects Hechuan Hotel when condition b (train arrival) is the first true condition.
- **HT-ht09-h01**: Maps conditions to hotels as [a → Songting, e AND d → Yunbo, b → Hechuan, c → Qinglan, default → Songting].

## Execution Checklist
1. Parse trip details into boolean conditions:
   - a: Meeting starts before 09:00 (true)
   - b: Train arrival (true)
   - c: ≥3 consecutive nights (true)
   - d: Arrival after 22:00 (true)
   - e: First visit (true)
   - f: ≥2 people (false)
2. Evaluate conditions in order [a, e AND d, b, c, default]:
   - a is true → select Songting Hotel (from HT-ht09-h01).
   - If a were false, check e AND d (true) → select Yunbo Hotel.
   - If e AND d were false, check b (true) → select Hechuan Hotel.
   - If b were false, check c (true) → select Qinglan Hotel.
   - If all false, default to Songting Hotel.

## Cautions
- Ensure condition evaluation order strictly follows [a, e AND d, b, c, default].
- Verify arrival time interpretation (22:00 cutoff) and transport type (train vs. other).
- Do not override hotel mappings defined in retrieved skills.
- If f is false (solo traveler), ensure condition mappings account for this.

Current observations and environment feedback always override this skill.