# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions (a, b, c) from business trip itineraries to select the correct contract hotel from four options, prioritizing the first true condition.

## Possible Strategies
1. Parse trip facts into the six structured conditions (a-f)
2. Evaluate conditions in strict priority order: a → b → c
3. Select the hotel mapped to the first true condition
4. Use the default hotel if all conditions are false

## Retrieved Lessons
- **ht-ht04-abstract-condition-eval**: Conditions must be evaluated in strict priority order (a → b → c). The first true condition determines the hotel selection.
- **HT-ht04-h15**: When condition a (early meeting) is true, Yunbo Hotel is selected. Incorrect submissions for Hechuan Hotel in similar cases indicate this mapping.
- **HT-ht04-h19**: When condition a is true and train arrival (b) is true, Hechuan Hotel is selected. However, this applies only if condition a is false and b is evaluated next.

## Execution Checklist
1. **Check condition a**: Does the first meeting start strictly before 09:00 on the morning after check-in?  
   - In this case: Yes (08:59 is true)
   - If true, select the hotel mapped to condition a (Yunbo Hotel based on HT-ht04-h15)

2. **If a is false**, check condition b: Is the lead guest's final intercity leg a train?  
   - In this case: Not applicable (a is true)

3. **If b is false**, check condition c: Does the booking cover at least three consecutive nights?  
   - In this case: Not applicable (a is true)

4. **If all conditions are false**, apply the default hotel selection (not applicable here)

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c). Skipping or reordering conditions may lead to incorrect selections.
- Hotel mappings are inferred from historical submissions and may vary between instances.
- The default hotel is only used when all conditions (a, b, c) are false.

Current observations and environment feedback always override this skill.