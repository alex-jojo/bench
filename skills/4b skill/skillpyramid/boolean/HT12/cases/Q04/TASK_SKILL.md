# HotelSelectorWithConditionPriority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on condition evaluation order and override rules, prioritizing specific conditions like arrival time and meeting start time.

## Possible Strategies
Evaluate conditions in order (a, d, c) and use the first true condition. If none are true, use the default. Override rules apply when multiple conditions are true.

## Retrieved Lessons
- **HechuanHotelSelector**: d overrides a when both are true.
- **HotelSelectionWithConditionPriority**: condition evaluation order and override rules.
- **HotelSelectionWithConditionHierarchy**: condition evaluation order and override rules.

## Execution Checklist
1. **Check condition a (meeting before 09:00)**: The meeting starts at 08:59, so a is true.
2. **Check condition d (arrival after 22:00)**: Arrival is at 22:00, so d is true.
3. **Check condition c (three consecutive nights)**: True.
4. **Override rule**: If d is true and a is also true, d overrides a. Thus, d is the first true condition.
5. **Select Hechuan Hotel** based on d being the first true condition.

## Cautions
- Ensure condition evaluation order is strictly followed.
- Override rules must be applied when applicable.
- Current observations and environment feedback always override this skill.