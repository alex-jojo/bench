# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions, prioritizing train arrivals and meeting times.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition **b** is true).
2. Verify arrival time against the 22:00 cutoff (condition **d** is true).
3. Confirm meeting time before 09:00 on the day after check-in (condition **a** is true).
4. Use the first true condition (b, d, or a) in order, or default to the fourth option if none apply.

## Retrieved Lessons
- **select-hechuan-on-train-arrival**: Select Hechuan Hotel when the lead guest arrives by train (condition **b** is true).
- **HT-ht09-h05**: Select Songting Hotel when arrival is at or after 22:00 (condition **d** is true).
- **HT-ht09-h19**: Select Yunbo Hotel when the booking covers three consecutive nights (condition **c** is true).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - The meeting is at 08:59, so **condition a is true**.  
   - **Select Yunbo Hotel** based on condition a.  
2. **Check condition b**: Lead guest arrives by train (conventional passenger train).  
   - **Condition b is true**, but condition a is evaluated first and takes precedence.  
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **Condition c is true**, but condition a is already true.  
4. **Default**: If all conditions are false, select Qinglan Hotel.  

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).  
- Prioritize train arrivals (condition b) over other factors if condition a is false.  
- Arrival time (condition d) and meeting time (condition a) are critical for decision-making.  
- The lead guest's first visit (condition e) and group size (condition f) are not applicable in this scenario.  

Current observations and environment feedback always override this skill.