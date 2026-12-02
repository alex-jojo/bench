# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the lead guest's travel details and company policy conditions, prioritizing the first true condition from the ordered list (a, b, c, d, e, f).

## Possible Strategies
1. Evaluate conditions in order of priority: a (meeting before 09:00 post-check-in), b (train intercity leg), c (three consecutive nights), d (arrival ≥22:00), e (first visit), f (at least two people).
2. Map the first true condition to the corresponding hotel selection.
3. If all conditions are false, use the default hotel option.

## Retrieved Lessons
- **Condition b (train arrival)**: When the lead guest arrives by train (b = true), Qinglan Hotel is selected (ht-ht09-h01).
- **Condition c (three consecutive nights)**: If the trip includes three or more consecutive nights (c = true), Yunbo Hotel is selected when combined with train arrival (ht-ht09-h12).
- **First-time visitor (e)**: If the lead guest is visiting for the first time (e = true) and arrives after 22:00 (d = true), Yunbo Hotel is selected (ht-ht09-h04).
- **Default logic**: If all conditions (a, b, c) are false, the default hotel is selected based on additional factors like arrival time and first-time visit status.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the day after check-in?  
   - **Result**: False (meeting at 09:10).
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - **Result**: True (intercity train arrival).  
   - **Action**: Select Qinglan Hotel (ht-ht09-h01).  
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - **Result**: True (5 consecutive nights), but condition b already triggered selection.  
4. **Check condition d**: Is the arrival time ≥22:00 on the check-in date?  
   - **Result**: True (23:10 arrival), but condition b already triggered selection.  
5. **Check condition e**: Is this the lead guest's first visit?  
   - **Result**: True, but condition b already triggered selection.  
6. **Check condition f**: Are there at least two people on the trip?  
   - **Result**: False (lead guest alone), but condition b already triggered selection.

## Cautions
- **Condition priority**: Conditions are evaluated in strict order (a → b → c → d → e → f). Earlier conditions override later ones.  
- **Arrival time (d)** and **meeting time (a)** require precise timing checks.  
- **Single occupancy (f)** and **consecutive nights (c)** must be validated.  
- **Default selection**: Only used when all conditions (a, b, c) are false.  
- **Conflict resolution**: If multiple conditions apply (e.g., b and c), condition b takes precedence due to evaluation order.  

Current observations and environment feedback always override this skill.