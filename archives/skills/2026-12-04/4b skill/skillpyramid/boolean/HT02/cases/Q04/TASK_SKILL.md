# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the lead guest's travel conditions and trip details according to the company's policy.

## Possible Strategies
Evaluate conditions a (meeting time), b (transport type), and c (stay duration) in order. If none are met, assess arrival time, first visit, and group size.

## Retrieved Lessons
- **HT-ht02-h01**: Select Songting Hotel when condition a (meeting before 09:00) is true.
- **HT-ht02-h14**: Select Hechuan Hotel when condition b (train arrival) is true.
- **HT-ht02-h18**: Use default logic for group size and first visit if no conditions apply.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - If true, select **Songting Hotel** (via HT-ht02-h01).  
   - If false, proceed to condition b.  

2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - If true, select **Hechuan Hotel** (via HT-ht02-h14).  
   - If false, proceed to condition c.  

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - If true, select **Hechuan Hotel** (via HT-ht02-h18).  
   - If false, proceed to condition d.  

4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - If true, select **Hechuan Hotel** (via HT-ht02-h18).  
   - If false, proceed to condition e.  

5. **Check condition e**: Lead guest's first visit to destination.  
   - If true, select **Hechuan Hotel** (via HT-ht02-h18).  
   - If false, proceed to condition f.  

6. **Check condition f**: At least two people on the trip.  
   - If true, select **Hechuan Hotel** (via HT-ht02-h18).  
   - If false, default to **Qinglan Hotel**.  

## Cautions
- Conditions are evaluated in strict order: a → b → c → d → e → f.  
- Prioritize condition a over b and c.  
- Default applies only when all conditions fail.  
- Ensure the lead guest's first visit (e) and group size (f) are checked only if earlier conditions are false.  
- Current observations and environment feedback always override this skill.