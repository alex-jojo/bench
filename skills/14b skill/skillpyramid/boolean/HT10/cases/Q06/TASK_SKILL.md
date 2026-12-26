# Hotel Policy Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on six predefined conditions (a-f) and company policy rules.

## Possible Strategies
1. Parse trip facts into boolean values for conditions a-f
2. Evaluate three ordered conditions using the facts
3. Select hotel based on first true condition or default if all are false

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps condition d (arrival ≥22:00) to Yunbo Hotel
- **HT-ht10-h19**: Handles condition d with fallback logic
- **HT-ht10-h17**: Evaluates combined conditions (e AND f)

## Execution Checklist
1. **Parse Facts**: Extract arrival time (20:40), lead guest's visit status (visited before), transportation (train), number of travelers (3), meeting time (14:00), and stay duration (1 night).
2. **Evaluate Conditions**:
   - **Condition d**: Arrival at 20:40 < 22:00 → false
   - **Condition e AND f**: e = false (visited before), f = true → false
   - **Condition b AND c**: b = true (train), c = false (1 night) → false
3. **Select Hotel**: All three conditions are false → use default hotel.

## Cautions
- Ensure correct mapping of facts to conditions
- Default hotel selection requires explicit definition (not provided in task, inferred as Hechuan Hotel based on fallback logic)
- Verify that all six facts are uniquely used across conditions

Current observations and environment feedback always override this skill.