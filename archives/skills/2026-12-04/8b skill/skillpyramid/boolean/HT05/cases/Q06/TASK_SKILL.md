# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, c in order. If none are true, apply the default logic.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. If true, select **Qinglan Hotel** (per HT-ht05-h02).  
2. **Evaluate Condition b**: Check if the lead guest's final intercity leg is a train. If true, select **Yunbo Hotel** (per HT-ht05-h16).  
3. **Evaluate Condition c**: Check if the booking covers at least three consecutive nights. If true, select **Hechuan Hotel** (per HT-ht05-h05).  
4. **Default**: If all conditions are false, prioritize **Hechuan Hotel** (based on e = true and f = true, as no other conditions apply).

## Retrieved Lessons
- **HT-ht05-h02**: If condition **a** is true, **Qinglan Hotel** is the correct choice.  
- **HT-ht05-h16**: If condition **b** is true (train), **Yunbo Hotel** is the correct choice.  
- **HT-ht05-h05**: If condition **b** is true (train), **Hechuan Hotel** is the correct choice.  
- **HT-ht05-h11**: If condition **a** is true, **Hechuan Hotel** is the correct choice.  

## Execution Checklist
1. **Check Meeting Time (a)**: The first meeting is at 14:00 (after 09:00) → **a is false**.  
2. **Check Intercity Leg (b)**: Final leg is a flight → **b is false**.  
3. **Check Stay Duration (c)**: Trip covers one night → **c is false**.  
4. **Default Logic**: Since **a, b, c** are all false, apply the default.  
   - **e = true** (first visit) and **f = true** (3 travelers) suggest **Hechuan Hotel** is the default.  

## Cautions
- Conditions may overlap; ensure correct mapping to hotel options.  
- Default logic may vary based on unlisted factors (e.g., e = true, f = true).  
- Avoid assuming condition mappings not explicitly stated in retrieved skills.  

Current observations and environment feedback always override this skill.