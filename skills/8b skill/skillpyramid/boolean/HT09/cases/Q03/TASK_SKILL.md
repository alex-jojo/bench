# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a, b, c in order and applying the first true condition's mapping.

## Possible Strategies
1. Evaluate conditions in strict order: a → b → c.
2. If condition c (three consecutive nights) is true, select Yunbo Hotel.
3. If all conditions are false, use the default logic.

## Retrieved Lessons
- **HT-ht09-h19**: Selects Yunbo Hotel when condition c (three consecutive nights) is true.
- **condition-to-hotel-selector**: Evaluates conditions sequentially and applies the first true condition's mapping.
- **HT-ht09-h05**: Uses condition d (arrival after 22:00) and f (group size ≥2) as fallback, but these are not applicable here.

## Execution Checklist
1. **Check condition a**: Meeting starts at 09:30 (after 09:00) → **false**.
2. **Check condition b**: Arrival via flight → **false** (only applies to train).
3. **Check condition c**: Stay is 3 consecutive nights → **true**.
4. **Select hotel**: Condition c is true → **Yunbo Hotel**.

## Cautions
- Conditions must be evaluated in order: a → b → c.
- Only applicable when conditions a, b, c are explicitly met or the default applies.
- Ensure accurate timing and transport type identification.

Current observations and environment feedback always override this skill.