# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the hotel based on the lead guest's arrival method, meeting time, and booking duration according to the company's travel policy conditions.

## Possible Strategies
Evaluate conditions a (meeting time), b (arrival method), c (nights), and d (arrival time) in order. The first true condition determines the hotel. If none are true, use the default.

## Retrieved Lessons
- **HT-ht03-h16**: If condition a (meeting at 08:59) is true, select Hechuan Hotel. If condition b (train arrival) is also true, delegate to train-arrival-songting-selection.
- **train-arrival-hotel-selection**: If condition b (train arrival) is true and is the first true condition, select Songting Hotel.
- **HT-ht03-h17**: Delegates to train-arrival-songting-selection when condition b is true and is the first true condition.
- **HT-ht03-h10**: If condition d (arrival after 22:00) is true, select Songting Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - **True**: Meeting at 08:59 → Hechuan Hotel.  
   - **False**: Proceed to check condition b.  

2. **Check condition b**: Lead guest arrives by train (conventional passenger train).  
   - **True**: If condition a is false, delegate to train-arrival-songting-selection.  
   - **False**: Proceed to check condition c.  

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - **True**: Proceed to check condition d.  
   - **False**: Use default.  

4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - **True**: Select Songting Hotel.  
   - **False**: Use default.  

5. **Check condition e**: First visit to the destination.  
   - **True**: Use default.  
   - **False**: Proceed to check condition f.  

6. **Check condition f**: At least two travelers.  
   - **True**: Use default.  
   - **False**: Use default.  

## Cautions
- **Condition order**: Always evaluate a → b → c → d in sequence.  
- **Delegation**: If condition a is true and condition b is also true, delegate to train-arrival-songting-selection.  
- **Time cutoffs**: Verify arrival time (21:59) is before 22:00 (condition d is false).  
- **Meeting time**: 08:59 is strictly before 09:00 (condition a is true).  

Current observations and environment feedback always override this skill.