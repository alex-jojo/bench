# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's travel conditions, including arrival method, meeting time, and group size.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, select the corresponding hotel. If none are true, use the default.

## Retrieved Lessons
- HT-ht03-h16: Hechuan Hotel for condition a (meeting at 08:59).
- HT-ht03-h17: Train arrival (condition b) delegates to train-arrival-songting-selection.
- HT-ht03-h10: Songting Hotel for condition b and d (arrival after 22:00).
- HT-ht03-h04: Group size (condition f) influences hotel selection when condition b is true.

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - The meeting is at 08:20, which is before 09:00 → **Condition a is true**.  
   - Select hotel based on condition a.  

2. **Check Condition b**: Lead guest arrives by train.  
   - Arrival is by car → **Condition b is false**.  

3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - Booking is for 2 nights → **Condition c is false**.  

4. **Default**: If no conditions are true, use the default hotel (Songting Hotel).  

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Verify arrival method and meeting time against cutoffs.  
- If condition a is true but the meeting time is earlier than 08:59, use the hotel logic from HT-ht03-h07 (Qinglan Hotel).  

Current observations and environment feedback always override this skill.