# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip by evaluating conditions a-f in order, with a focus on condition d (arrival ≥22:00 on check-in date) mapping to Yunbo Hotel.

## Possible Strategies
1. Evaluate conditions in the order defined by company policy, prioritizing condition d if true.
2. Use the single-condition-hotel-selector to map true conditions to specific hotels.
3. Apply fallback logic if no conditions are met.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps condition d (arrival ≥22:00) to Yunbo Hotel.
- **HT-ht10-h19**: Evaluates condition d with fallback logic for combined conditions (d + e).
- **HT-HT10-H01**: Maps condition a (early meeting) to Hechuan Hotel, but this is not applicable here.

## Execution Checklist
1. **Check condition d**: Arrival time is 23:00 on check-in date (≥22:00) → **True**.
2. **Map to hotel**: Use single-condition-hotel-selector to select **Yunbo Hotel** for condition d.
3. **Verify no higher-priority conditions**: Conditions a (false), b (false), and f (false) do not override condition d.
4. **Confirm no conflicting rules**: Feedback H05 does not apply here (condition a is false).

## Cautions
- Ensure condition d is evaluated first if true.
- Do not apply condition a or e rules when condition d is true.
- Verify that the lead guest's arrival time is correctly interpreted as local time.

Current observations and environment feedback always override this skill.