# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel based on the company's travel policy and the business trip itinerary, evaluating conditions in a specific priority order.

## Possible Strategies
Evaluate conditions in the priority order (a > d > e > c > b > f) to identify the first true condition. Map this condition to the corresponding hotel selection rule using retrieved skills.

## Retrieved Lessons
- **evaluate-conditions-for-hotel-selection**: Defines the priority order (a > d > e > c > b > f) for evaluating conditions.
- **HT-ht01-h18**: Selects Qinglan Hotel when the first true condition is **e** (first visit) and **b** (train travel) is also true.
- **HT-ht01-h16**: Selects Yunbo Hotel when the first true condition is **b** (train travel) and **f** (trip includes at least two people) is true.

## Execution Checklist
1. **Parse trip details** to determine truth values for conditions a-f:
   - **a**: Check if the first meeting after check-in is before 09:00. (False: meeting at 14:00)
   - **d**: Check if arrival is ≥22:00 on check-in date. (False: arrival at 20:40)
   - **e**: Check if this is the lead guest's first visit. (True)
   - **c**: Check if the booking covers at least three consecutive nights. (False: one night)
   - **b**: Check if the lead guest's final intercity leg is a train. (True: high-speed train)
   - **f**: Check if at least two people are traveling. (True: 3 travelers)

2. **Evaluate conditions in priority order** (a > d > e > c > b > f):
   - **a** is false.
   - **d** is false.
   - **e** is true. This is the first true condition.

3. **Map the first true condition (e)** to the corresponding hotel selection rule:
   - Since **e** is true and **b** (train) is also true, **HT-ht01-h18** applies. Select **Qinglan Hotel**.

4. **Verify** that no higher-priority conditions override this selection. No higher-priority conditions (a, d) are true.

## Cautions
- Ensure correct interpretation of time comparisons (e.g., 22:00 cutoff for condition d).
- Verify that intercity travel type (train vs. other) correctly determines condition b.
- Confirm that the first true condition is evaluated in the correct priority order (a > d > e > c > b > f).
- If no conditions are true, use the default hotel selection (not applicable here as e is true).

Current observations and environment feedback always override this skill.