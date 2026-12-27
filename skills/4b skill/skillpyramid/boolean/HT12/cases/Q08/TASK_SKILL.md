# HotelSelectorWithConditionPriority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the first true condition from a prioritized set of criteria, ensuring adherence to the company's travel policy.

## Possible Strategies
Evaluate conditions in order (a, b, c, d, e, f). If a condition is true, apply its rule. If all conditions are false, use the default. Priority is given to condition d (arrival after 22:00) overriding condition a (meeting before 09:00) when both are true.

## Retrieved Lessons
- **HechuanHotelSelector**: Condition d overrides a when both are true, and Hechuan Hotel is selected for d-based scenarios.
- **HotelSelectionWithConditionPriority**: Conditions are evaluated in strict order (a → b → c → d → e → f), with d overriding a when both are true.
- **HotelSelectionWithConditionHierarchy**: Ensures condition evaluation order and override rules are followed.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in. If true, select Songting Hotel (but only if d is false).
2. **Check condition b**: Lead guest arrives by train. If true, select Songting Hotel.
3. **Check condition c**: Booking covers at least three consecutive nights. If true, select Qinglan Hotel.
4. **Check condition d**: Hotel arrival is at or after 22:00. If true and a is false, select Hechuan Hotel.
5. **Check condition e**: Lead guest is visiting for the first time. If true, select Hechuan Hotel.
6. **Check condition f**: At least two travelers. If true, select Hechuan Hotel.
7. **Default**: If all conditions are false, select Qinglan Hotel.

## Cautions
- Ensure condition evaluation order is strictly followed (a → b → c → d → e → f).
- If d is true and a is also true, d overrides a, and Hechuan Hotel is selected.
- Verify that all six facts are applied exactly once across conditions and the default.
- Current observations and environment feedback always override this skill.