# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel mode, arrival time, meeting schedule, and first-time visit status.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If none are true, apply the default rules based on arrival time, first visit, and trip size.

## Retrieved Lessons
- HT-ht07-h13: Use meeting time to determine hotel selection.
- HT-ht07-h18: Apply arrival time rules for flights.
- HT-ht07-h16: Use first visit and stay duration for three-night stays.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - Meeting is at 09:10 → **False**.

2. **Check condition b**: Final intercity leg is a train.  
   - Arrived by car → **False**.

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - 2-night stay → **False**.

4. **Apply default rules**:  
   - **Condition d**: Arrival at or after 22:00 on check-in date → 23:10 → **True**.  
   - **Condition e**: First visit → **True**.  
   - **Condition f**: At least two people → **False**.  

   Since all three conditions (a, b, c) are false, use the default. The default is determined by the lead guest's first visit (e) and arrival time (d). The default hotel is **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Default rules must be applied when all three conditions are false.  
- Verify that arrival time (d) and first visit (e) are correctly assessed for the default.  
- The default is "Qinglan Hotel" when no conditions are met.  
- Current observations and environment feedback always override this skill.