# hotel-selection-policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on meeting time, transportation mode, and stay duration according to company travel rules.

## Possible Strategies
Evaluate conditions in order (a, b, c) to select the hotel. Use the first true condition; default applies if all are false. Prioritize train arrivals (condition b) over meeting time (condition a) when applicable.

## Retrieved Lessons
- HT-ht05-h06: Prioritizes train arrival (b) over meeting time (a).
- HT-ht05-h11: Selects Hechuan Hotel when a or b is true.
- HT-ht05-h10: Uses train arrival (b) or three-night stay (c) logic.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - Meeting at 08:30 → **a = true**.  
2. **Check condition b**: Final intercity leg is a train.  
   - High-speed train arrival → **b = true**.  
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - One-night stay → **c = false**.  
4. **Check condition d**: Arrival at or after 22:00.  
   - Arrival at 19:30 → **d = false**.  
5. **Check condition e**: First visit → **e = true**.  
6. **Check condition f**: At least two travelers → **f = true**.  

**Decision**: Since **b = true** (train arrival), prioritize condition b. Select **Hechuan Hotel** based on train arrival logic.

## Cautions
- Conditions are evaluated in strict order (a → b → c).  
- Train arrivals (b) take precedence over meeting time (a) when both are true.  
- Verify all rule criteria (e.g., arrival time, stay duration) are met before applying a condition.  
- Current observations and environment feedback always override this skill.