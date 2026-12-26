# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate hotel selection based on company policy conditions for business trips, prioritizing arrival time, meeting schedules, and guest history.

## Possible Strategies
Evaluate conditions in priority order (d, e AND f, a) using fact truth values. Map the first true condition to its corresponding hotel using predefined rules. If no conditions match, use the default.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps arrival ≥22:00 on check-in date to **Yunbo Hotel**.
- **HT-ht10-h19**: Evaluates **d** first, then **d + e**, and defaults to other conditions if **d** is false.
- **HT-ht10-h17**: Maps **e AND f** (first visit + ≥2 travelers) to **Qinglan Hotel** (corrected from prior error).
- **HT-HT10-H01**: Maps early meetings (a) to **Hechuan Hotel**, but **HT-ht10-h05** rules out Hechuan when **a** is true and **e** is also true.

## Execution Checklist
1. **Check arrival time against condition d**:
   - If arrival is ≥22:00 on check-in date (true), select **Yunbo Hotel**.
2. **If d is false, check e AND f**:
   - If lead guest is visiting for the first time (**e = true**) and trip includes ≥2 travelers (**f = true**), select **Qinglan Hotel**.
3. **If neither d nor e AND f is true, check condition a**:
   - If meeting starts strictly before 09:00 on the morning after check-in (true), select **Hechuan Hotel** (but **HT-ht10-h05** rules this out if **e** is also true).
4. **If all conditions are false, use the default hotel**.

## Cautions
- Conditions must be evaluated in strict priority order (d > e AND f > a).
- **HT-ht10-h05** explicitly rules out **Hechuan Hotel** when **a** is true and **e** is also true.
- Arrival time comparisons require local time zone awareness.
- Meeting time thresholds are strict (e.g., 08:59 is true, 09:00 is false).

Current observations and environment feedback always override this skill.