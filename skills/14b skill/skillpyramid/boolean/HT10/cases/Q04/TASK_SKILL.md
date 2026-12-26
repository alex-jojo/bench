# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for business trips by evaluating three ordered conditions (a, d, f) and a default, using the company's travel policy.

## Possible Strategies
Evaluate conditions in the order of a → d → f, applying the first true condition to select the hotel. If all are false, use the default. Use the single-condition-hotel-selector for mapping conditions to hotels.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps condition **d** (arrival ≥22:00 on check-in date) to **Yunbo Hotel**.
- **HT-ht10-h05**: Rules out **Hechuan Hotel** when condition **a** is true (but **a** is false in this case).
- **HT-HT10-H01**: Maps **a** to **Hechuan Hotel**, but feedback H05 overrides this when **a** is true (not applicable here).

## Execution Checklist
1. **Parse trip facts**:
   - **a**: Meeting starts strictly before 09:00 on the day after check-in? (False, meeting at 08:20 is after 09:00).
   - **d**: Arrival ≥22:00 on check-in date? (True, arrival at 23:10).
   - **f**: At least two travelers? (True, lead guest + 1 colleague).
2. **Evaluate conditions in order**:
   - If **a** is true → use **Hechuan Hotel** (but **a** is false).
   - If **d** is true → use **Yunbo Hotel** (applies here).
   - If **f** is true and **d** is false → fallback to default (not needed here).
3. **Apply the first true condition**:
   - **d** is true → select **Yunbo Hotel**.
4. **Fallback to default** if all conditions are false (not applicable here).

## Cautions
- **Condition order is critical**: Always evaluate **a** first, then **d**, then **f**.
- **Feedback H05**: Overrides **Hechuan Hotel** selection when **a** is true (not applicable here).
- **Ensure facts are correctly mapped**: Use the single-condition-hotel-selector for accurate mapping to hotels.

Current observations and environment feedback always override this skill.