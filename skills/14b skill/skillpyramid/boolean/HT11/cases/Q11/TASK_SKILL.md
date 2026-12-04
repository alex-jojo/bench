# Hotel Selection Conditional Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip by evaluating sequential conditions (a-f) and applying the first true condition's mapping, with Qinglan Hotel as the fallback if no conditions are met.

## Possible Strategies
1. **Evaluate conditions in order**: Check conditions (a, b, c, d, e, f) sequentially, using the first true condition to determine the hotel.
2. **Map conditions to hotels**: Based on retrieved examples, condition a (early meeting) maps to **Songting Hotel**, condition d (late arrival) maps to **Yunbo Hotel**, and combinations like b AND c (train + 3 nights) map to **Hechuan Hotel**.
3. **Fallback to default**: If all conditions are false, select **Qinglan Hotel**.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Conditions must be evaluated in order, with the first true condition determining the hotel. Qinglan Hotel is the default if no conditions apply.
- **HT-ht11-h19**: If condition **a** (meeting before 09:00) is true, select **Songting Hotel**. In this case, the meeting is at 08:30, so **a** is true.
- **HT-ht11-h09**: If **a** and **d** (arrival ≥ 22:00) are true, select **Yunbo Hotel**. However, **a** takes precedence over **d** in the evaluation order.
- **HT-ht11-h06**: If **b** (train) and **c** (three nights) are true, select **Hechuan Hotel**. In this case, **c** is false (1-night stay), so this condition does not apply.

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the morning after check-in?  
   - **True**: Select **Songting Hotel** (based on HT-ht11-h19).  
   - **False**: Proceed to evaluate condition d.

2. **Check condition d**: Is arrival at or after 22:00 on the check-in date?  
   - **True**: Select **Yunbo Hotel** (based on HT-ht11-h09).  
   - **False**: Proceed to evaluate condition e.

3. **Check condition e**: Is this the lead guest's first visit?  
   - **True**: Consider other conditions (e.g., **b** or **f**).  
   - **False**: Proceed to default.

4. **Default**: If all conditions are false, select **Qinglan Hotel**.

## Cautions
- **Condition precedence**: **a** takes priority over **d** and **b** in the evaluation order. If **a** is true, other conditions are not evaluated.
- **Ambiguity in mappings**: Explicit condition-to-hotel mappings (e.g., **a** → **Songting**, **d** → **Yunbo**) are inferred from examples and may not be universally defined.
- **Stay duration**: Condition **c** (three nights) is false in this case, so combinations involving **c** (e.g., **b** AND **c**) do not apply.
- **Default fallback**: Only use **Qinglan Hotel** if **a**, **d**, and other conditions are explicitly false.

Current observations and environment feedback always override this skill.