# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and the trip itinerary.

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, select Qinglan Hotel.
2. **Check Condition b**: Verify if the lead guest's intercity leg is a train (conventional or high-speed). If true, select Yunbo Hotel.
3. **Check Condition c**: Confirm if the booking covers three consecutive nights. If true, select Hechuan Hotel.
4. **Default**: If all conditions are false, select the default hotel (Qinglan Hotel).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: If true, Qinglan Hotel is selected (HT-ht05-h02, HT-ht05-h20). 
- **Condition b (train arrival)**: If true, Yunbo Hotel is selected (HT-ht05-h16). 
- **Condition c (three consecutive nights)**: If true, Hechuan Hotel is selected (HT-ht05-h11). 
- **Default**: If all conditions fail, Qinglan Hotel is selected (HT-ht05-h06).

## Execution Checklist
1. **Evaluate Condition a**: 
   - If the meeting starts strictly before 09:00 (e.g., 08:59), select **Qinglan Hotel**.
   - If false, proceed to Condition b.
2. **Evaluate Condition b**: 
   - If the lead guest's intercity leg is a train (conventional or high-speed), select **Yunbo Hotel**.
   - If false, proceed to Condition c.
3. **Evaluate Condition c**: 
   - If the booking covers three consecutive nights, select **Hechuan Hotel**.
   - If false, use the default option.
4. **Default**: 
   - If all conditions are false, select **Qinglan Hotel**.

## Cautions
- **Conflicting Rules**: Conditions a and b may conflict. Prioritize condition a if both are true. 
- **Train Type**: Ensure the intercity leg is explicitly a train (conventional or high-speed) for condition b. 
- **Arrival Time**: Verify the arrival time against the 22:00 cutoff for condition d if applicable. 
- **First Visit**: If the lead guest is visiting for the first time (condition e), this may influence the selection but is not explicitly mapped in the given rules. 

Current observations and environment feedback always override this skill.