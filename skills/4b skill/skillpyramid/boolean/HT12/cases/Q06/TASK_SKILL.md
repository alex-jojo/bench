# Hotel Selection Based on Arrival Time and Meeting Time

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on condition evaluation order, with condition d (arrival after 22:00) overriding condition a (meeting before 09:00) when both are true. 

## Possible Strategies
Evaluate conditions in order: a → b → c → d → e → f. If d is true and is the first true condition, select Hechuan Hotel. If d is true and overrides a, select Hechuan Hotel. Otherwise, follow the default rule.

## Retrieved Lessons
- **HechuanHotelSelector**: Overrides condition a with d when both are true. 
- **HotelSelectionWithConditionPriority**: Prioritizes condition evaluation order and d overrides a.
- **HT-ht12-h01**: Uses condition d for arrival after 22:00.

## Execution Checklist
1. **Check arrival time**: The lead guest arrives at 23:10, which is after 22:00 → **d is true**.
2. **Check meeting time**: The meeting starts at 09:10, which is after 09:00 → **a is false**.
3. **Check condition order**: Since d is true and is the first true condition (a, b, c are false), **d takes precedence**.
4. **Apply rule for d**: Select **Hechuan Hotel** as per the override rule.

## Cautions
- Ensure arrival time is interpreted as local time.
- Verify that the lead guest's travel method (car) does not trigger condition b.
- If d is true but not the first true condition, follow the default rule (Qinglan Hotel).