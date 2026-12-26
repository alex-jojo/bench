# Hotel Selection for Meeting Time and Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on prioritized conditions: meeting time (a), arrival method (b), and stay duration (c). If none apply, use the default option.

## Possible Strategies
1. **Check condition a**: Meeting starts before 09:00 (true in this case)
2. **Check condition b**: Train arrival (false - coach used)
3. **Check condition c**: 3+ consecutive nights (true)
4. **Default**: Use fallback if all conditions fail

## Retrieved Lessons
- **Condition a priority**: When a meeting starts before 09:00 (08:59), Qinglan Hotel is selected (HT-ht01-h19)
- **Coach arrival**: Condition b is false for coach travel (hotel-selection-train-arrival)
- **Stay duration**: 3 nights meets condition c, but a takes precedence

## Execution Checklist
1. **Verify condition a**: First meeting at 08:59 → **True**
2. **Check condition b**: Coach arrival → **False**
3. **Confirm condition c**: 3 consecutive nights → **True**
4. **Apply priority**: Condition a is first true → Select **Qinglan Hotel**
5. **Validate default**: Only used if all conditions fail (not applicable here)

## Cautions
- Conflicting rules for condition a require prioritizing HT-ht01-h19 (Qinglan Hotel)
- Arrival method (coach) explicitly sets condition b to false
- Always verify condition order (a > b > c) before default

Current observations and environment feedback always override this skill.