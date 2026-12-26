# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate hotel selection for business trips using the company's travel policy, which maps specific conditions to contract hotels.

## Possible Strategies
Evaluate three ordered conditions derived from the trip details, prioritizing the first true condition. Use retrieved skill mappings for condition-to-hotel associations, with fallback to default if all conditions are false.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps condition **d** (arrival ≥22:00 on check-in date) to **Yunbo Hotel**.
- **HT-ht10-h05**: Rules out **Hechuan Hotel** for condition **a** scenarios when **e** (first visit) is true.
- **HT-HT10-H01**: Maps condition **a** (early morning meeting) to **Hechuan Hotel**.

## Execution Checklist
1. Parse trip details to identify relevant facts:
   - **a**: Meeting starts strictly before 09:00 on the morning after check-in (true in this case: 08:59).
   - **b**: Final intercity leg is a train (false: intercity coach).
   - **c**: Booking covers at least three consecutive nights (true: 3 nights).
   - **d**: Arrival ≥22:00 on check-in date (false: 21:59).
   - **e**: First visit to the city (false: lead guest has visited before).
   - **f**: At least two people on the trip (false: only lead guest).

2. Evaluate conditions in sequence:
   - **Condition a** is true (meeting at 08:59), so **Hechuan Hotel** is initially selected via **HT-HT10-H01**.
   - **HT-ht10-h05** rules out **Hechuan Hotel** only when **a** and **e** are both true. Since **e** is false, this rule does not apply.
   - **Condition c** is true (3 nights), which maps to **Qinglan Hotel** via **HT-ht10-h11**. However, **a** is evaluated first and is true, so **Qinglan Hotel** is not selected.

3. Apply default selection if all conditions are false. No conditions are false in this case.

## Cautions
- Feedback H05 may override direct condition mappings when **a** and **e** are both true, but this does not apply here.
- Must verify if **a** is truly applicable when other facts (like **b**) conflict.
- Default selection logic is not explicitly defined in retrieved skills.

Current observations and environment feedback always override this skill.