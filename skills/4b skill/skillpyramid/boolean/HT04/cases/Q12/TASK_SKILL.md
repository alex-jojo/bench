# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy and the specific conditions outlined in the task structure.

## Possible Strategies
Evaluate the six conditions in sequence to determine the first true condition, then select the corresponding hotel. If no conditions are met, use the default. The conditions are evaluated in the order: a, b, c, d, e, f.

## Retrieved Lessons
- HT-ht04-h03: Train arrival triggers condition b, which may override other conditions.
- HT-ht04-h07: Condition a (meeting before 09:00) delegates to shared evaluation logic.
- condition-evaluation-hotel-selection: Ensures conditions are evaluated in strict priority order (a-f).
- HT-ht04-h08-revised: General logic for applying condition evaluation results.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the day after check-in.  
   - The meeting starts at 08:30, which is before 09:00 → **True**.  
   - **Select Hechuan Hotel** (per HT-ht04-h07).  

2. **Check Condition b**: Final intercity leg is a train.  
   - The route is a high-speed train → **True**.  
   - However, since condition a is already true, this is not used.  

3. **Check Condition c**: Booking covers at least three nights.  
   - The stay is for one night → **False**.  

4. **Check Condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival at 23:00 → **True**.  
   - However, condition a is already true, so this is not used.  

5. **Check Condition e**: Lead guest's first visit to the destination.  
   - True → **Used for verification**, but not the deciding factor.  

6. **Check Condition f**: At least two travelers on the trip.  
   - True → **Used for verification**, but not the deciding factor.  

**Final Decision**: Condition a is true, so Hechuan Hotel is selected.

## Cautions
- Ensure all conditions are evaluated in the correct order (a-f).  
- Verify that the stay duration and arrival time align with the cutoff times specified in the task structure.  
- If condition a is false, evaluate condition b (train arrival) next.  
- If no conditions are met, default to the fourth option (Qinglan Hotel).