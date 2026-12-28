# Hotel Selection Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's itinerary, prioritizing conditions a, b, c, and applying the default policy when necessary.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00 on the day after check-in). 
2. If false, evaluate condition b (train arrival). 
3. If false, evaluate condition c (three consecutive nights). 
4. If all three are false, apply the default policy based on first visit and arrival timing.

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritize conditions a → b → c → d. 
- **HT-ht08-h19**: Select Hechuan Hotel if condition a and e (first visit) are true. 
- **HT-ht08-h20**: Select Qinglan Hotel if condition d (arrival after 22:00) is true.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in? 
   - Meeting is at 09:10 → **False**.
2. **Check condition b**: Lead guest arrived by train? 
   - Arrived by car → **False**.
3. **Check condition c**: Booking covers three consecutive nights? 
   - Only 2 nights → **False**.
4. **Apply default policy**: 
   - Lead guest is visiting for the first time (e = true). 
   - Arrival time is 23:10 (after 22:00) → condition d = true. 
   - Default policy (Qinglan Hotel) is used when a, b, c are false.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c). 
- Default policy (Qinglan Hotel) is used only when a, b, c are all false. 
- First visit (e) and arrival timing (d) are not considered unless a, b, c are false. 
- The default is Qinglan Hotel as per the problem's structure. 

Current observations and environment feedback always override this skill.