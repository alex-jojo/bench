# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the first true condition in the evaluation sequence (a → b → c) or the default (d) if all are false.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00), b (train arrival), c (three consecutive nights).
2. Select the hotel mapped to the first true condition.
3. If all conditions are false, use the default logic (condition d).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Select **Yunbo Hotel** (ht-ht09-h07).
- **Condition b (train arrival)**: Select **Qinglan Hotel** (ht-ht09-h01).
- **Condition d (arrival after 22:00)**: If combined with f (group ≥ 2), select **Songting Hotel** (HT-ht09-h05).
- **Default logic**: Use when all conditions a, b, c are false.

## Execution Checklist
1. **Check condition a**: The first meeting starts at 08:20, which is strictly before 09:00 → **a = true**.
2. **Select hotel for a**: Since **a = true**, choose **Yunbo Hotel**.
3. **Verify other conditions**: 
   - **b = true** (train arrival), but **a** is already true.
   - **c = true** (5 nights), but **a** is already true.
   - **d = true** (arrival at 23:10), but **a** is already true.
   - **f = false** (traveling alone).

## Cautions
- **Condition priority**: Always evaluate a → b → c in order.
- **Conflicting mappings**: If multiple skills suggest different hotels for the same condition, prioritize the most specific or latest retrieved skill.
- **Default fallback**: Only use the default (d) if all a, b, c are false.

Current observations and environment feedback always override this skill.