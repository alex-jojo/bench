# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, evaluating conditions related to arrival time, transportation mode, meeting times, and trip duration.

## Possible Strategies
Evaluate conditions in order (a, b, c) to determine the first applicable rule. If none apply, use the default. Conditions assess meeting time, transportation type, stay duration, and arrival timing.

## Retrieved Lessons
- HT-ht05-h10: Selects Hechuan Hotel for train arrivals (condition b is true).
- HT-ht05-h06: Prioritizes train arrival (condition b) over meeting time (condition a).
- HT-ht05-h11: Selects Hechuan Hotel when condition a (early meeting) or condition b (train arrival) is true.

## Execution Checklist
1. **Check condition b (train arrival):** The lead guest's final intercity leg is a high-speed train (true). 
   - Since condition b is true, use the Hechuan Hotel selection logic from HT-ht05-h10.
2. **Verify other conditions:** 
   - Condition a (meeting before 09:00) is false (meeting starts at 09:30).
   - Condition c (three consecutive nights) is false (stay is one night).
   - Condition d (arrival after 22:00) is false (arrival at 19:30).
   - Condition e (first visit) is false (lead guest has visited before).
   - Condition f (at least two people) is false (only the lead guest is traveling).
3. **Apply priority rules:** Since condition b is true, Hechuan Hotel is selected regardless of other conditions.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c).
- Verify that all facts (a-f) are used exactly once across conditions.
- Prioritize train arrivals (condition b) over other conditions when applicable.
- Current observations and environment feedback always override this skill.