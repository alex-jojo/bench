# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's travel conditions, including arrival method, meeting time, and booking duration.

## Possible Strategies
Evaluate conditions a (meeting start time), b (intercity transport type), and c (booking duration) in order. Use the first true condition; if none apply, use the default. Specifically, prioritize condition a (meeting at 08:59) when true, as it is the first condition to evaluate.

## Retrieved Lessons
- **HT-ht03-h16**: Selects Hechuan Hotel when the lead guest's first meeting after check-in starts at 08:59 (condition a is true).
- **train-arrival-hotel-selection**: Delegates to train-arrival-songting-selection when the lead guest arrives by train (condition b is true).
- **HT-ht03-h17**: Evaluates conditions in order, delegating to train-arrival-songting-selection when condition b is true.
- **HT-ht03-h10**: Selects Songting Hotel when the lead guest arrives by train and the arrival is after 22:00 on the check-in date (condition d is true).

## Execution Checklist
1. **Check condition a**: The lead guest's first meeting after check-in starts at 08:59.  
   - **True**: Condition a is true, so select Hechuan Hotel as per HT-ht03-h16.  
   - **False**: Proceed to check condition b (train arrival).  

2. **Check condition b**: The lead guest arrives by train.  
   - **True**: Delegates to train-arrival-songting-selection. However, since condition a is already true, this step is skipped.  
   - **False**: Proceed to check condition c (booking duration).  

3. **Check condition c**: The booking covers at least three consecutive nights.  
   - **True**: This condition is satisfied, but since condition a is already true, it is not used.  

4. **Check condition d**: The hotel arrival is at or after 22:00 on the check-in date.  
   - **False**: The arrival is at 21:59, so this condition is not met.  

5. **Default**: If none of the conditions apply, select the default hotel (Songting Hotel).

## Cautions
- **Condition Order**: Always evaluate conditions in strict order (a → b → c → d).  
- **Arrival Time**: Confirm the arrival time matches the cutoff (22:00) for condition d.  
- **Meeting Time**: Ensure the meeting starts strictly before 09:00 for condition a.  
- **Train Arrival**: If condition b is true, delegate to train-arrival-songting-selection, but only if condition a is false.  

Current observations and environment feedback always override this skill.