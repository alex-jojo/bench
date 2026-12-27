# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating the three conditions in order.

## Possible Strategies
1. Check condition a (meeting time) first.
2. If a is false, check condition b (transport type).
3. If b is false, check condition c (stay duration).
4. If all three are false, use the default option.

## Retrieved Lessons
- HT-ht04-h07: Delegates to shared condition evaluation when condition a is true.
- HT-ht04-h03: Delegates to shared condition evaluation when condition b is true.
- HT-ht04-h18: Delegates to shared condition evaluation when condition c is true.
- condition-evaluation-hotel-selection: Evaluates all six conditions in order and applies the first true condition's rule.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.
   - The lead guest's meeting starts at 08:20, which is before 09:00. **Condition a is true**.
2. **Apply condition a rule**: Delegate to shared condition evaluation.
   - The shared skill evaluates conditions a-f in order and applies the first true condition's hotel rule.
3. **Verify condition a rule**: Since a is true, the hotel is selected based on condition a's rule.
   - The default hotel is used only if all conditions are false.

## Cautions
- Ensure conditions are evaluated in strict order (a-f).
- The default applies only if all three conditions (a, b, c) are false.
- Always verify the lead guest's travel details against the conditions.
- If the lead guest's first visit to the city (condition e) is false, it does not override the evaluation order.
- The final hotel selection must follow the first true condition's rule, not the default.