# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (early meeting), b (train arrival), and c (three-night stay) in order. Select the hotel corresponding to the first true condition. If all false, use the default policy.

## Possible Strategies
1. Evaluate conditions in strict order: a → b → c
2. Check if any condition is true and select the mapped hotel
3. If all false, apply default logic

## Retrieved Lessons
- HT-ht09-h19: Select Yunbo Hotel when condition c (three consecutive nights) is true
- condition-to-hotel-selector: Evaluate conditions sequentially and apply first true condition's mapping

## Execution Checklist
- Check if condition a is true (meeting before 09:00): False (meeting starts at 09:30)
- Check if condition b is true (train arrival): False (flight and taxi)
- Check if condition c is true (three consecutive nights): True (3-night stay)
- Select hotel mapped to first true condition (c = true → Yunbo Hotel)

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c)
- Verify all facts (a-f) are uniquely applied across conditions
- The default policy is only used when all conditions are false

Current observations and environment feedback always override this skill.