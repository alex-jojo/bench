# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the first true condition in the evaluation sequence, ensuring alignment with company travel policy.

## Possible Strategies
Evaluate conditions in order of priority (a, b, c) to determine the hotel. If no conditions are met, use the default option.

## Retrieved Lessons
- HT-ht02-h01: If condition a (meeting before 09:00) is true, select Songting Hotel.
- HT-ht02-h14: If condition b (train arrival) is true, select Hechuan Hotel.
- HT-ht02-h18: If condition c (three consecutive nights) is true, select Hechuan Hotel.

## Execution Checklist
1. **Check Condition a**:  
   - Meeting starts strictly before 09:00 on the morning after check-in.  
   - **True** (meeting starts at 08:30, which is before 09:00).  
   - **Action**: Select Songting Hotel (via HT-ht02-h01).  

2. **If Condition a is false**:  
   - Check Condition b:  
     - Lead guest's final intercity leg is a train (true).  
     - **Action**: Select Hechuan Hotel (via HT-ht02-h14).  

3. **If Condition b is false**:  
   - Check Condition c:  
     - Booking covers at least three consecutive nights (true).  
     - **Action**: Select Hechuan Hotel (via HT-ht02-h18).  

4. **If all conditions are false**:  
   - Use the default option (Qinglan Hotel).

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Verify that all facts are applied correctly without cross-condition conflicts.  
- The lead guest's first visit (condition e) does not override condition a if it is evaluated first.  
- The stay duration (condition c) is true but is overridden by condition a.  

Current observations and environment feedback always override this skill.