# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for business trips based on the company's travel policy conditions (a, d, e&f) in order, with a default of Qinglan Hotel.

## Possible Strategies
Evaluate conditions in the order of a → d → e&f. Use the first true condition to select the hotel. If all conditions are false, default to Qinglan Hotel. Apply feedback H05 to rule out Hechuan Hotel when condition a is true and e is true.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps arrival ≥22:00 on check-in date to Yunbo Hotel.
- **HT-ht10-h19**: Evaluates condition d with fallback logic, prioritizing Yunbo Hotel.
- **HT-ht10-h17**: Handles combined condition e&f (first visit + ≥2 travelers) by delegating to shared logic.
- **HT-HT10-H01**: Maps condition a to Hechuan Hotel, but **HT-ht10-h05** overrides this when feedback H05 applies.

## Execution Checklist
1. **Check condition a** (meeting starts before 09:00 the day after check-in):
   - If true, **rule out Hechuan Hotel** per feedback H05 and proceed to next condition.
2. **Check condition d** (arrival ≥22:00 on check-in date):
   - If true, select **Yunbo Hotel** via the single-condition-hotel-selector.
3. **Check combined condition e&f** (first visit + ≥2 travelers):
   - If true, select the hotel mapped to this condition (e.g., Qinglan Hotel).
4. If all conditions are false, default to **Qinglan Hotel**.

## Cautions
- **Feedback H05** explicitly rules out Hechuan Hotel when condition a is true and e is true, even if HT-HT10-H01 would otherwise map to it.
- Ensure condition d is evaluated after a but before e&f, as per the task's ordered condition hierarchy.
- The default (Qinglan Hotel) is only used if all conditions are false.

Current observations and environment feedback always override this skill.