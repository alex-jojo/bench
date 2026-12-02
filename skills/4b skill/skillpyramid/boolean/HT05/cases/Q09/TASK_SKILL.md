# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, evaluating conditions related to arrival mode, meeting time, and booking duration.

## Possible Strategies
Evaluate conditions in order (a, b, c) and select the first true condition. If all are false, use the default. Prioritize train arrivals and meeting times.

## Retrieved Lessons
- **HT-ht05-h18**: Selects Hechuan Hotel when the lead guest arrives by train (condition b is true) or a meeting starts before 09:00 (condition a is true), prioritizing train arrivals.
- **train-arrival-hechuan**: Selects Hechuan Hotel specifically for trips arriving by train, overriding other conditions when applicable.
- **HT-ht05-h11**: Selects Hechuan Hotel when condition a (early meeting) or condition b (train arrival) is true, prioritizing train arrivals.

## Execution Checklist
1. **Check condition a**: Is the meeting start time strictly before 09:00 on the morning after check-in?  
   - In this case, the meeting starts at 09:00, so **a = false**.
2. **Check condition b**: Is the lead guest's final intercity leg a train (conventional passenger train)?  
   - Yes, so **b = true**.  
   - **Use Hechuan Hotel** as per condition b.
3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - Yes, so **c = true**.  
   - However, condition b takes precedence.
4. **Check condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - Yes, so **d = true**.  
   - This supports condition b's validity.
5. **Check condition e**: Is this the lead guest's first visit to the destination city?  
   - Yes, so **e = true**.  
   - This supports condition b's validity.
6. **Check condition f**: Are there at least two people on the trip?  
   - Yes, so **f = true**.  
   - This supports condition b's validity.

## Cautions
- Ensure conditions are evaluated in order (a, b, c).  
- Verify that all facts are applied correctly, and prioritize train arrivals when applicable.  
- If condition b is true, Hechuan Hotel is selected regardless of other conditions.  
- If condition b is false, evaluate remaining conditions (c, d, e, f) in order.  
- Current observations and environment feedback always override this skill.