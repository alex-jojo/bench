# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the first true condition (a, b, c, d, e, f) in the ordered evaluation. If no conditions are true, use the default.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. Use HT-ht11-h13 for condition a (meeting before 09:00) → Songting Hotel.
3. Use HT-ht11-h20 for condition b (train arrival) → Hechuan Hotel.
4. Use HT-ht11-h12 for conditions c or b → Hechuan Hotel.
5. Default to other hotels if no conditions apply.

## Retrieved Lessons
- HT-ht11-h13: Condition a (meeting before 09:00) → Songting Hotel.
- HT-ht11-h20: Condition b (train arrival) → Hechuan Hotel.
- HT-ht11-h12: Conditions c or b → Hechuan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - Meeting at 08:45 → **True**.  
   - Select **Songting Hotel**.  
2. **Check condition b**: Final intercity leg is a train.  
   - Route is flight + metro → **False**.  
3. **Check condition c**: Booking covers at least three nights.  
   - Trip is for one night → **False**.  
4. **Check condition d**: Arrival at or after 22:00.  
   - Arrival at 20:40 → **False**.  
5. **Check condition e**: First visit to destination.  
   - Lead guest has visited before → **False**.  
6. **Check condition f**: At least two people on trip.  
   - Only lead guest → **False**.  

**First true condition is a → Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify arrival time and transport mode against the task's specifics.  
- If conditions are ambiguous (e.g., arrival time near cutoff), prioritize the first true condition.  
- Current observations and environment feedback always override this skill.