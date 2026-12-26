# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (three-night stay) in order of priority.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select **Hechuan Hotel** (confirmed by HT-ht05-h11). 
2. **Evaluate Condition b**: If a is false, check if the lead guest's final intercity leg is a train. If true, select **Yunbo Hotel** (confirmed by HT-ht05-h16). 
3. **Evaluate Condition c**: If a and b are false, check if the booking covers three consecutive nights. If true, select **Qinglan Hotel** (confirmed by HT-ht05-h02). 
4. **Default Option**: If all conditions are false, select **Songting Hotel** (ruled out by HT-ht05-h06 for condition a).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Confirmed to map to **Hechuan Hotel** (HT-ht05-h11). Rules out **Songting Hotel** (HT-ht05-h06). 
- **Condition b (train arrival)**: Confirmed to map to **Yunbo Hotel** (HT-ht05-h16). 
- **Condition c (three-night stay)**: Confirmed to map to **Qinglan Hotel** (HT-ht05-h02). 

## Execution Checklist
1. **Check Condition a**: 
   - Is the meeting time strictly before 09:00 on the day after check-in? 
   - If yes, select **Hechuan Hotel**. 
2. **If Condition a is false, check Condition b**: 
   - Is the lead guest's final intercity leg a train? 
   - If yes, select **Yunbo Hotel**. 
3. **If Conditions a and b are false, check Condition c**: 
   - Does the booking cover three consecutive nights? 
   - If yes, select **Qinglan Hotel**. 
4. **If all conditions are false**: 
   - Select **Songting Hotel** as the default. 

## Cautions
- **Conflicting Mappings**: Condition a has conflicting mappings (Hechuan vs. Qinglan). Prioritize **Hechuan Hotel** based on HT-ht05-h11. 
- **Priority Order**: Always evaluate conditions in order **a > b > c**. 
- **Arrival Time**: Condition d (arrival time) is not applicable here as arrival is at 19:30 (before 22:00). 

Current observations and environment feedback always override this skill.