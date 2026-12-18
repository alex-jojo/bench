# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the first true condition from the prioritized set of trip-related criteria (a → b → c). If all conditions are false, uses the default option.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00 next day), b (train arrival), c (three consecutive nights)
2. Use the first true condition to select the corresponding hotel
3. If all conditions are false, use the default hotel

## Retrieved Lessons
- **HT-ht08-h01**: Prioritize train arrival (condition b) when applicable
- **HT-ht08-h17**: Override with Hechuan Hotel for first-time visitors (condition e)
- **hotel-selection-a**: Select Songting Hotel for early meetings (condition a)
- **HT-ht08-h04**: Exclude Songting Hotel when condition a is true based on feedback

## Execution Checklist
1. **Verify condition a**: Check if first meeting is before 09:00 (14:00 → false)
2. **Check condition b**: Confirm train arrival (high-speed train → true)
3. **Confirm condition c**: Verify booking covers three nights (1 night → false)
4. **Apply default**: If all conditions false, use default hotel
5. **Special case e**: Lead guest has visited before (e = false) → no override
6. **Special case f**: Group size ≥2 (3 travelers → true, but not directly relevant to hotel selection)

## Cautions
- Conditions must be evaluated in strict order (a → b → c)
- Train arrival (b = true) takes precedence over other conditions
- Exclude Songting Hotel when condition a is true based on feedback
- Ensure arrival time cutoffs (d) are verified even if not explicitly mentioned
- Group size (f) influences conditions but doesn't directly map to a hotel

Current observations and environment feedback always override this skill.