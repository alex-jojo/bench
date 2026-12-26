# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four available options (Songting, Yunbo, Hechuan, Qinglan) based on the company's travel policy, which evaluates conditions in a strict priority order.

## Possible Strategies
1. Parse the trip details to identify which of the six conditions (a-f) are true.
2. Evaluate conditions in the strict priority order: **a > d > e > c > b > f**.
3. Use the first true condition to map to the appropriate hotel using pre-defined rules.
4. If no conditions apply, use the default hotel (not explicitly defined in this task).

## Retrieved Lessons
- **HT-ht01-h09**: Selects Qinglan Hotel when conditions **c (three consecutive nights)** and **b (train travel)** are true, with **c** being the first true condition in priority order.
- **HT-ht01-h13**: Selects Qinglan Hotel when **d (arrival ≥22:00)** is the first true condition.
- **HT-ht01-h16**: Selects Yunbo Hotel when **b (train travel)** is the first true condition and **f (≥2 travelers)** is also true.
- **HT-ht01-h18**: Selects Qinglan Hotel when **e (first visit)** is the first true condition and **b (train travel)** is also true.
- **evaluate-conditions-for-hotel-selection**: Evaluates conditions in the strict priority order to identify the first true condition.

## Execution Checklist
1. **Parse Trip Details**:
   - Identify which of the six conditions (a-f) are true based on the trip itinerary.
   - Example: For the given trip, conditions **a (meeting before 09:00)**, **d (arrival ≥22:00)**, **e (first visit)**, **c (three consecutive nights)**, **b (train travel)**, and **f (≥2 travelers)** are all true.

2. **Evaluate Conditions in Priority Order**:
   - **Condition a**: Meeting starts before 09:00 on the morning after check-in. 
     - *True* in this case (08:30).
   - **Condition d**: Arrival at or after 22:00 on the check-in date.
     - *True* in this case (23:00).
   - **Condition e**: First visit to the destination.
     - *True* in this case.
   - **Condition c**: At least three consecutive nights.
     - *True* in this case (3 nights).
   - **Condition b**: Train is the final intercity leg.
     - *True* in this case (high-speed train).
   - **Condition f**: At least two travelers.
     - *True* in this case (2 people).

3. **Select Hotel Based on First True Condition**:
   - **Condition a** is the first true condition in the priority order. However, no retrieved skill explicitly maps to **a** being the first true condition.
   - If **a** is the first true condition, the default hotel (not explicitly defined in this task) would be used. However, since the task specifies that all four hotels are available and within budget, and the default is not provided, this scenario may require further clarification.

4. **Fallback to Default**:
   - If **a** is not explicitly mapped to a hotel, the next true condition in the priority order is **d** (arrival ≥22:00). According to **HT-ht01-h13**, if **d** is the first true condition, **Qinglan Hotel** is selected.

5. **Final Decision**:
   - Since **a** is the first true condition, but no rule exists for it, and **d** is the next true condition, **Qinglan Hotel** is selected based on **HT-ht01-h13**.

## Cautions
- **Strict Priority Order**: Conditions must be evaluated in the exact order: **a > d > e > c > b > f**. Deviating from this order may lead to incorrect hotel selection.
- **Default Hotel Uncertainty**: The default hotel is not explicitly defined in the task, which may lead to ambiguity if no conditions apply.
- **Arrival Time Cutoff**: Condition **d** requires a strict 22:00 cutoff. Arrivals before 22:00 (e.g., 21:59) would not trigger **d**.
- **First Visit Override**: Condition **e** (first visit) may override other conditions if it is the first true condition in the priority order.

Current observations and environment feedback always override this skill.