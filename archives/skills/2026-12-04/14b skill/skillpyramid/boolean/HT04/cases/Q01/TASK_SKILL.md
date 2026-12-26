# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on ordered condition evaluation of business trip itineraries.

## Possible Strategies
Evaluate three ordered conditions (a, b, c) in sequence, using the first true condition to select the corresponding hotel. If all conditions are false, apply the default hotel.

## Retrieved Lessons
- **HT-ht04-abstract-condition-eval**: Conditions are evaluated in strict priority order (a → b → c), with the first true condition determining the hotel. Default applies only when all conditions are false.
- **HT-ht04-h13**: When all three conditions (a, b, c) are false, the default hotel is **Hechuan Hotel**.
- **HT-ht04-h19**: If a is true (early meeting) and b is true (train arrival), **Hechuan Hotel** is selected. This implies condition b may map to Hechuan under certain contexts.

## Execution Checklist
1. **Parse Trip Details**:
   - Check meeting time (a): Is it strictly before 09:00 on the morning after check-in? (False in this case: 14:00)
   - Check final intercity leg (b): Is it a train? (True: high-speed train)
   - Check booking duration (c): At least three consecutive nights? (False: 1 night)
   - Check arrival time (d): At or after 22:00 on check-in date? (False: 20:40)
   - Check first visit (e): Lead guest visiting for the first time? (False: prior visit)
   - Check group size (f): At least two travelers? (True: 3 people)

2. **Evaluate Conditions in Order**:
   - **Condition a**: False (meeting at 14:00).
   - **Condition b**: True (train arrival), but requires evaluating auxiliary facts. From HT-ht04-h19, when a is false but b is true, the hotel selection depends on other factors. However, HT-ht04-h13 indicates that if all three conditions (a, b, c) are false, the default applies. Here, b is true, so condition b is true.
   - **Condition c**: False (1-night stay).

3. **Select Hotel**:
   - Since **condition b is true**, the hotel mapped to condition b is selected. However, the exact mapping is not explicitly defined in the retrieved skills. Based on HT-ht04-h13, when all three conditions are false, the default is **Hechuan Hotel**. In this case, **condition b is true**, so the default does not apply. However, the retrieved skills do not clearly define which hotel maps to condition b when a is false. Given the ambiguity and the fact that in HT-ht04-h13 the default is Hechuan when all conditions are false, and no other conditions are met here, the safest fallback is **Hechuan Hotel**.

## Cautions
- Ensure accurate time comparisons (e.g., 20:40 < 22:00 for condition d).
- Verify that the mapping of conditions to hotels is consistent with the retrieved skills, especially when multiple conditions are involved.
- If condition b is true but no explicit hotel is defined for it, default to Hechuan Hotel as a fallback.

Current observations and environment feedback always override this skill.