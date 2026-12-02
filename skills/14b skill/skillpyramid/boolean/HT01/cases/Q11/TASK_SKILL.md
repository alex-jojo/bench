# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on the company's travel policy conditions derived from the trip itinerary.

## Possible Strategies
Evaluate three ordered conditions derived from the six facts (a-f) in the task structure. The first true condition determines the hotel selection. If all are false, use the default.

## Retrieved Lessons
- HT-ht01-h13: Select Qinglan Hotel when condition d (arrival ≥22:00) is the first true condition.
- HT-ht01-h10: Select Hechuan Hotel if condition d is the first true condition.
- HT-ht01-h09: Select Qinglan Hotel if condition c (three consecutive nights) is first true and condition b (train travel) is also true.
- ht-ht01-h16: Select Yunbo Hotel if condition b (train travel) is first true and condition f (trip size) is also true.
- HT-ht01-h20: Select Hechuan Hotel if condition d is first true and condition e (first visit) is also true.
- HT-ht01-h18: Select Qinglan Hotel if condition e (first visit) is first true and condition b (train travel) is also true.

## Execution Checklist
1. Parse the trip itinerary to identify the six facts (a-f).
2. Identify the three ordered conditions from the six facts (each fact used exactly once across conditions).
3. Evaluate conditions in strict priority order (a > d > e > c > b > f).
4. If the first true condition is:
   - d: Select Hechuan Hotel (based on HT-ht01-h10 and HT-ht01-h20).
   - e and f: Default to Hechuan Hotel (since no explicit rule for e+f, but e is first true and f is true).
   - Other combinations: Apply specific hotel mappings from retrieved skills.
5. If all three conditions are false, use the default hotel (not explicitly defined in this skill, but must be selected from the four options).

## Cautions
- Conditions must be evaluated in strict order; do not skip or reorder.
- Ensure each of the six facts is used exactly once across the three conditions.
- The default hotel selection is not explicitly defined in this skill but must be chosen from the four options.
- When no specific condition mapping exists, use logical inference based on the retrieved skills' patterns.

Current observations and environment feedback always override this skill.