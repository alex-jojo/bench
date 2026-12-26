# Hotel Selector by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct hotel based on the company's travel policy conditions (a, b, c) and default fallback when all conditions are false.

## Possible Strategies
Evaluate conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) in sequence. Use the first true condition to select a hotel. If all are false, use the default hotel (Hechuan Hotel).

## Retrieved Lessons
- **Condition-a-hotel-selector**: Ensures strict evaluation order and default fallback logic.
- **HT-ht08-h10**: Default hotel (Hechuan) is used when all conditions are false.
- **HT-ht08-h16**: Confirms Hechuan Hotel is the default when conditions a, b, c are false.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00?  
   - **Result**: False (meeting starts at 09:10).
2. **Check condition b**: Intercity leg is train?  
   - **Result**: False (arrived by car).
3. **Check condition c**: Booking covers three consecutive nights?  
   - **Result**: False (2 consecutive nights).
4. **Default**: All conditions false → Use default hotel (Hechuan Hotel).

## Cautions
- Assumes conditions are evaluated in order (a → b → c).
- Requires accurate timing data for arrival and meetings.
- Default hotel (Hechuan) is used only when all conditions are false.

Current observations and environment feedback always override this skill.