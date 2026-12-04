# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on the company's travel policy, which evaluates conditions a through f in a specific order.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if condition a (early meeting) is true
2. Check if condition b (train arrival + late arrival) is true
3. Check if condition c (three nights) combined with d (late arrival) is true
4. Use default Qinglan Hotel if all conditions are false

## Retrieved Lessons
- HT-ht08-h15: Meeting time before 09:00 triggers Songting Hotel
- HT-ht08-h01: Train arrival + late arrival triggers Yunbo Hotel
- atomic-condition-check: Shared reusable operation for evaluating individual conditions

## Execution Checklist
1. Evaluate condition a: Check if the first meeting after check-in starts strictly before 09:00
   - Meeting starts at 09:00 → Condition a is false
2. Evaluate condition b: Check if lead guest arrived by train and at or after 22:00
   - Arrived by intercity coach (bus) → Condition b is false
3. Evaluate condition c AND d: Check if booking has 3+ nights AND arrival at or after 22:00
   - 3 nights booked AND arrival at 22:00 → Condition c AND d is true
4. Select Yunbo Hotel as the result of condition c AND d being true

## Cautions
- Ensure conditions are evaluated in the correct order
- Verify that each of the six facts is used exactly once across the three conditions
- Default option must be clearly defined for when all conditions are false

Current observations and environment feedback always override this skill.