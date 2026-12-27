# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, c in order and applying the first true condition or default.

## Possible Strategies
1. Evaluate condition a (meeting time) first.
2. If a is false, evaluate condition b (intercity transport).
3. If b is false, evaluate condition c (stay duration).
4. If none of a, b, c are true, use the default (fourth option).

## Retrieved Lessons
- HT-ht04-h03: Use shared condition evaluation when final intercity leg is a train.
- HT-ht04-h07: Apply Songting Hotel when meeting starts before 09:00.
- HT-ht04-h16: Select Songting Hotel when condition a is true.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting starts at 09:30 → **False**.
2. **Check condition b**: Final intercity leg is a train.  
   - Route is a flight → **False**.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - Stay is 3 nights → **True**.  
   - Apply hotel rule for condition c (specific rule not explicitly defined in retrieved skills).
4. **Default**: If all conditions are false, select the fourth option (Qinglan Hotel).

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c).
- Verify that each condition uses distinct facts from the six provided.
- If condition c's rule is not explicitly defined, default to the fourth option.
- Current observations and environment feedback always override this skill.