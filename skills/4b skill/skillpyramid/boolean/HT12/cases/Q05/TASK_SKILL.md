# Hotel Selector Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on condition evaluation order, with explicit override rules (e.g., d overrides a) while maintaining strict condition evaluation order and default fallbacks.

## Possible Strategies
Evaluate conditions a → b → c → d → e → f in order. If any condition is true, select the corresponding hotel. If none are true, use the default. Prioritize d over a when both are true.

## Retrieved Lessons
- **HechuanHotelSelector**: Overrides a when d is true and both are true.
- **HotelSelectionWithConditionPriority**: Ensures condition evaluation order and override rules.
- **HotelSelectionWithConditionHierarchy**: Maintains strict condition hierarchy and default fallbacks.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - Meeting is at 09:30 → **a is false**.  
2. **Check condition b**: Final intercity leg is a train.  
   - Route is a flight → **b is false**.  
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - Stay is 3 nights → **c is true**.  
4. **Check condition d**: Arrival after 22:00.  
   - Arrival at 19:30 → **d is false**.  
5. **Check condition e**: First visit to the city.  
   - Lead guest is visiting for the first time → **e is true**.  
6. **Check condition f**: At least two people on the trip.  
   - Only the lead guest → **f is false**.  

**First true condition is c (three nights)** → Select **Qinglan Hotel**.  

## Cautions
- Ensure conditions are evaluated in the specified order (a → b → c → d → e → f).  
- If d is true and overrides a, select Hechuan Hotel.  
- If e is true after c, c takes precedence due to evaluation order.  
- Always verify that all facts are applied correctly as per the task structure.  

Current observations and environment feedback always override this skill.