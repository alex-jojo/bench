# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel for a business trip based on the company's travel policy, prioritizing train arrivals and meeting times.

## Possible Strategies
Evaluate the six conditions (a, b, c, d, e, f) in order of priority: a (meeting time), b (train arrival), d (arrival timing), then c (stay duration), e (first visit), and f (group size). Use the first true condition's rule; if none apply, use the default.

## Retrieved Lessons
- **HT-ht05-h06**: Prioritizes train arrivals (condition b) over meeting times (condition a).
- **HT-ht05-h18**: Uses meeting start time (condition a) or train arrival (condition b), with train arrival taking precedence.
- **HT-ht05-h11**: Combines meeting and train logic to select Hechuan Hotel when either condition is true.

## Execution Checklist
1. **Condition a**: Check if the meeting starts before 09:00 on the morning after check-in.  
   - Meeting at 08:20 → **True**.  
   - Use rule for condition a (meeting time).  

2. **Condition b**: Verify the lead guest arrives by train.  
   - Arrival by train → **True**.  
   - Since condition a is already true, this step is skipped.  

3. **Condition d**: Confirm arrival after 22:00 on check-in date.  
   - Arrival at 23:10 → **True**.  
   - Since condition a is true, this step is skipped.  

4. **Condition c**: Check for at least three consecutive nights.  
   - 5-night stay → **True**.  
   - Since condition a is true, this step is skipped.  

5. **Condition e**: Confirm this is the lead guest's first visit.  
   - Lead guest has visited before → **False**.  

6. **Condition f**: Verify at least two people on the trip.  
   - Two travelers → **True**.  
   - Since condition a is true, this step is skipped.  

## Cautions
- Conditions must be evaluated in strict order.  
- Default applies only when all three conditions (a, b, c) fail.  
- Train arrival (condition b) prioritizes over meeting time (condition a) when both are true.  
- Arrival timing (condition d) is only relevant if conditions a, b, or c are false.  

Current observations and environment feedback always override this skill.