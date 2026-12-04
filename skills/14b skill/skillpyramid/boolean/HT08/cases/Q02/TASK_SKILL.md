# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel based on the company's travel policy using ordered conditions (a-f) and a default option.

## Possible Strategies
Evaluate three ordered conditions using atomic checks:
1. Check if condition **a** (early meeting) and **e** (first visit) are both true → **Songting Hotel**
2. Check if condition **c** (three+ nights) and **d** (late arrival) are both true → **Yunbo Hotel**
3. Check if condition **b** (train arrival) and **f** (group size ≥2) are both true → **Hechuan Hotel**
If all are false, select **Qinglan Hotel** as default.

## Retrieved Lessons
- **HT-ht08-h02**: Select **Songting Hotel** when **a** (early meeting) and **e** (first visit) are both true.
- **HT-ht08-h15**: Select **Songting Hotel** when **a** (early meeting) is true.
- **HT-ht08-h19**: Select **Hechuan Hotel** when **a** (early meeting) is true.
- **atomic-condition-check**: Reusable operation for evaluating individual conditions (a-f).

## Execution Checklist
1. [Check condition a] Use `atomic-condition-check` with:
   - Condition identifier: **a**
   - Input: Meeting time (08:45) and check-in date
   - Result: **True** (meeting before 09:00)
2. [Check condition e] Use `atomic-condition-check` with:
   - Condition identifier: **e**
   - Input: First-time visit status
   - Result: **True** (first visit)
3. If **a AND e** is true, select **Songting Hotel**.
4. If **a AND e** is false, check **c AND d**:
   - [Check condition c] Use `atomic-condition-check` with:
     - Condition identifier: **c**
     - Input: 4 consecutive nights
     - Result: **True**
   - [Check condition d] Use `atomic-condition-check` with:
     - Condition identifier: **d**
     - Input: Arrival at 00:20 (after 22:00)
     - Result: **True**
   - If **c AND d** is true, select **Yunbo Hotel**
5. If **c AND d** is false, check **b AND f**:
   - [Check condition b] Use `atomic-condition-check` with:
     - Condition identifier: **b**
     - Input: Final intercity leg is a flight
     - Result: **False** (not a train)
   - [Check condition f] Use `atomic-condition-check` with:
     - Condition identifier: **f**
     - Input: Only lead guest traveling
     - Result: **False** (group size < 2)
   - If **b AND f** is true, select **Hechuan Hotel**
6. If all conditions are false, select **Qinglan Hotel** as default.

## Cautions
- Ensure conditions are evaluated in strict order (a AND e → c AND d → b AND f).
- Verify all timing comparisons use **local destination time**.
- Do not assume conditions beyond the first true result.
- Only **Songting Hotel** is selected when **a AND e** are true, even if other conditions (like **c AND d**) are also true.

Current observations and environment feedback always override this skill.