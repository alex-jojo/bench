# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip by evaluating conditions a through f in sequence, following company travel policy rules.

## Possible Strategies
Evaluate conditions in strict order (a → b → c → d → e → f). When condition a is true (meeting starts before 09:00 after check-in), select Songting Hotel. If condition a is false but condition b (train arrival) and c (three+ nights) are both true, select Songting Hotel. For other scenarios, use the shared condition evaluation framework.

## Retrieved Lessons
- HT-ht12-h12: When condition a is true, Songting Hotel is the correct selection.
- HT-ht12-h15: Songting Hotel is selected when both conditions b (train arrival) and c (three+ nights) are true.
- ht-evaluate-conditions-in-order: Conditions must be evaluated in strict sequence (a → b → c → d → e → f).

## Execution Checklist
1. Check if condition a applies (meeting starts strictly before 09:00 on the morning after check-in):
   - In this case, the meeting starts at 08:20, which satisfies condition a.
2. If condition a is true, select Songting Hotel.
3. If condition a is false, check condition b (train arrival) and c (three+ consecutive nights):
   - This case has 2 consecutive nights (c is false), so this rule does not apply.
4. If no conditions apply, use the shared evaluation framework to determine the hotel.

## Cautions
- Strictly follow the condition evaluation order (a → b → c → d → e → f).
- Arrival time comparisons must use local time and precise cutoffs (e.g., 22:00).
- First-time visitor status (e) affects condition applicability but is false in this case.

Current observations and environment feedback always override this skill.