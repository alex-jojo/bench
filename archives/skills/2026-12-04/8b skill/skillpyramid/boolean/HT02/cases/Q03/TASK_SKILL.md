# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for company travel policies.

## Possible Strategies
1. **Evaluate conditions in strict priority order**: Check if the meeting starts before 09:00 (condition a), then verify train-based arrival (condition b), then confirm three consecutive nights (condition c).
2. **Apply condition-specific mappings**: 
   - If condition a is true (meeting before 09:00), select **Hechuan Hotel**.
   - If condition b is true (train arrival), select **Hechuan Hotel**.
   - If condition c is true (three consecutive nights), select **Hechuan Hotel**.
3. **Default logic**: If all conditions a, b, c are false, use arrival time (d), first visit status (e), and group size (f) to determine:
   - If arrival ≥22:00, select **Songting Hotel**.
   - If first visit (e) is true, select **Hechuan Hotel**.
   - If group size ≥2 (f), select **Yunbo Hotel**.
   - Otherwise, select **Qinglan Hotel**.

## Retrieved Lessons
- **condition-to-hotel-mapper**: Maps conditions to hotels using priority order. Train arrival (b) and three consecutive nights (c) prioritize **Hechuan Hotel**. Arrival time (d) and first visit (e) influence default logic. Group size (f) defaults to **Yunbo Hotel** if applicable.

## Execution Checklist
- **Check condition a**: Is the first meeting strictly before 09:00 on the day after check-in?  
  - **Answer**: No (meeting starts at 09:10).  
- **Check condition b**: Is the lead guest's arrival via train?  
  - **Answer**: Yes (intercity train). **Select Hechuan Hotel**.  
- **Check condition c**: Are at least three consecutive nights booked?  
  - **Answer**: Not required (5 nights, but condition b already triggered).  
- **Default logic**: Not reached since condition b is true.  

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c).  
- Arrival time (d) and group size (f) only influence the default logic if all primary conditions (a, b, c) are false.  
- The lead guest's first visit (e) and solo travel (f) are secondary factors.  
- Always verify the first true condition in the evaluation sequence.  

Current observations and environment feedback always override this skill.