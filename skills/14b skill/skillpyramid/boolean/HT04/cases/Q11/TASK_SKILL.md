# Hotel Selection Based on Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Hotel Selection based on business trip itineraries, evaluating three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply a default selection.

## Possible Strategies
Evaluate conditions **a → b → c** in sequence:
1. **Condition a**: Meeting starts strictly before 09:00 on the morning after check-in
2. **Condition b**: Final intercity leg is a train (high-speed or conventional)
3. **Condition c**: Booking covers at least three consecutive nights

Use retrieved lessons to map conditions to hotels:
- If **b AND c** are true → **Songting Hotel** (HT-ht04-h03)
- If **a** is true (meeting before 09:00) → **Qinglan Hotel** (HT-ht04-h05)
- If **b** is true and **Hechuan Hotel** is invalid → **Yunbo Hotel** (HT-ht04-h09)

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Ordered conditional evaluation framework with strict a → b → c sequence
- **HT-ht04-h03**: If **b AND c** are true, select **Songting Hotel**
- **HT-ht04-h05**: When **a** is true (meeting before 09:00), **Qinglan Hotel** is correct
- **HT-ht04-h09**: If **a** is true but **Yunbo Hotel** is incorrect, consider default or other conditions
- **HT-ht04-h14**: Avoid **Hechuan Hotel** when **b** is true (train arrival)

## Execution Checklist
1. **Check Condition a**: Is the first meeting the day after check-in before 09:00?
   - In this case: **True** (meeting at 08:30)
2. **If a is true**: Map to **Qinglan Hotel** (HT-ht04-h05)
3. **If a is false**, check **Condition b**: Is the final intercity leg a train?
   - In this case: **True** (high-speed train)
4. **If b is true**, check **Condition c**: At least 3 consecutive nights?
   - In this case: **True** (3 nights)
5. **If b AND c are true**: Select **Songting Hotel** (HT-ht04-h03)
6. **If all conditions false**: Use default (likely **Hechuan Hotel**), but avoid when **b** is true (HT-ht04-h14)

## Cautions
- **Condition a takes precedence** over b and c. If a is true, do not evaluate b or c.
- **Avoid Hechuan Hotel** when **b** is true (HT-ht04-h14)
- **Verify condition order** strictly: a → b → c
- **Default mapping is ambiguous**; use historical data for resolution

Current observations and environment feedback always override this skill.