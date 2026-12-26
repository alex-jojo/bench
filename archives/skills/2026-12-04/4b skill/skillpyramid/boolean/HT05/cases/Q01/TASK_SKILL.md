# Hotel Selection Based on Meeting Time and Travel Method

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's meeting time (condition a) and travel method (condition b), prioritizing meeting time when applicable.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00) first. If true, select Yunbo Hotel (as per HT-ht05-h17).  
2. If condition a is false, check condition b (train arrival). If true, select Hechuan Hotel (as per HT-ht05-h12).  
3. If neither applies, use the default (condition d: arrival after 22:00).  

## Retrieved Lessons
- **HT-ht05-h17**: Select Yunbo Hotel when condition b is false (flight/Coach) and condition a is true (meeting before 09:00).  
- **HT-ht05-h12**: Prioritize train arrivals (condition b) over other conditions.  
- **HT-ht05-h01**: Use condition d (arrival after 22:00) if conditions a/b are false.  

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:45 (before 09:00) → **True**.  
2. **Check condition b**: Final intercity leg is a flight → **False**.  
3. **Apply HT-ht05-h17**: Since b is false and a is true, select **Yunbo Hotel**.  
4. **Verify other conditions**:  
   - Condition c (three nights): False (trip is one night).  
   - Condition d (arrival after 22:00): False (arrival at 20:40).  
   - Condition e (first visit): False (guest has visited before).  
   - Condition f (two+ people): False (only lead guest).  

## Cautions
- Ensure condition a is strictly before 09:00 (08:59 is true, 09:00 is false).  
- If the lead guest’s final leg is a train, prioritize condition b (Hechuan Hotel).  
- Single-night stays (condition c false) do not override condition a.  
- Always confirm the lead guest’s arrival time against the 22:00 cutoff (condition d) if conditions a/b are false.  

Current observations and environment feedback always override this skill.