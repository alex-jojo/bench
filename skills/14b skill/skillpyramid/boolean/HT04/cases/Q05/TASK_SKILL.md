# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a, b, c) in sequence to select the appropriate contract hotel from four options, with a fallback default when all conditions fail.

## Possible Strategies
1. Parse trip details to determine truth values of conditions a-f
2. Evaluate conditions in strict order: a → b → c
3. Map first true condition to corresponding hotel option
4. Use default hotel if all conditions are false

## Retrieved Lessons
- From **HT-ht04-h15**: When condition a is true (meeting before 09:00) and arrival is by train (b = true), select **Yunbo Hotel** instead of Qinglan Hotel.
- From **HT-ht04-h17**: Rule out **Songting Hotel** when condition a is true and e = false (not first visit).
- From **ht-ht04-abstract-condition-eval**: Conditions must be evaluated in strict priority order (a → b → c), with the first true condition determining the hotel selection.

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the morning after check-in?
   - In this case: Meeting starts at 08:20 → **a = true**
2. **If a is true**: Select the hotel mapped to condition a (Yunbo Hotel based on HT-ht04-h15).
3. **If a is false**, check condition b: Is the final intercity leg a train?
   - In this case: Train arrival → **b = true**, but a is already true so this step is skipped.
4. **If b is true**, check condition c: Are there at least three consecutive nights?
   - In this case: 5 nights → **c = true**, but a is already true so this step is skipped.
5. **If all conditions are false**, select the default hotel (Hechuan Hotel).

## Cautions
- Strictly follow the evaluation order: a → b → c
- Arrival time must be interpreted in local time (as specified in task)
- "First visit" status (e) affects hotel selection
- Traveling alone (f = false) impacts group size considerations
- Conflicting historical submissions suggest careful validation of hotel mappings for condition a

Current observations and environment feedback always override this skill.