# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's itinerary and company travel policy, using the first true condition (a-f) in priority order.

## Possible Strategies
1. Check conditions a-f in sequence: a (meeting time), b (train arrival), c (nights), d (arrival time), e (first visit), f (trip size).
2. Use the first true condition's rule to select the hotel.
3. If no conditions are true, use the default hotel.

## Retrieved Lessons
- **HT-ht09-h01**: Train arrival (condition b) requires checking in order and using the first true condition.
- **HT-ht09-h11**: Early meeting (condition a) selects Songting Hotel.
- **HT-ht09-h17**: Condition prioritization ensures a is checked before b.
- **HT-ht09-h08**: Delegates condition evaluation to a shared skill for consistency.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - **True**: Meeting at 08:59 → **Songting Hotel** selected.  
   - **False**: Proceed to check condition b.  
2. **Check condition b**: Lead guest arrives by train (conventional passenger train).  
   - **True**: Train arrival → **Hechuan Hotel** (per HT-ht09-h09).  
   - **False**: Proceed to check condition c.  
3. **Check condition c**: Booking covers at least 3 consecutive nights.  
   - **True**: 3 nights → **Hechuan Hotel** (per HT-ht09-h11).  
   - **False**: Proceed to check condition d.  
4. **Check condition d**: Hotel arrival at or after 22:00.  
   - **False**: Arrival at 21:59 → **Songting Hotel** (per HT-ht09-h11).  
   - **True**: Proceed to check condition e.  
5. **Check condition e**: First visit to the city.  
   - **False**: Guest has visited before → **Songting Hotel**.  
   - **True**: Proceed to check condition f.  
6. **Check condition f**: At least two people on the trip.  
   - **False**: Only lead guest → **Songting Hotel** (default).  

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c → d → e → f).  
- If condition a is true, it overrides all subsequent conditions.  
- Ensure the lead guest's arrival method (train) and meeting time are correctly interpreted.  
- The default hotel (Qinglan) is used only if no conditions apply.  
- Always verify the lead guest's visit history (e) and trip size (f) when applicable.  

Current observations and environment feedback always override this skill.