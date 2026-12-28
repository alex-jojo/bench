# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation method, and meeting schedules.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, apply the corresponding hotel selection. If none are true, use the default. Specifically, condition a (meeting time) takes precedence if true, followed by condition b (transportation method), then condition c (stay duration).

## Retrieved Lessons
- HT-ht03-h16: Hechuan Hotel for condition a (meeting at 08:59).
- HT-ht03-h10: Songting Hotel for condition b (train arrival) and d (arrival after 22:00).
- HT-ht03-h17: General evaluation of conditions, delegating to specialized skills for condition b.

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - In this case, the meeting is at 08:45, so **condition a is true**.  
2. **Check Condition b**: Lead guest arrives by train (condition b is true for train, false for flight/car).  
   - The lead guest's route is a flight, so **condition b is false**.  
3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - The trip is for one night, so **condition c is false**.  
4. **Apply First True Condition**: Since condition a is true, select the hotel based on condition a.  
   - According to HT-ht03-h07, if condition a is true (meeting before 09:00), select **Qinglan Hotel**.  

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).  
- If condition a is true but the meeting time is not explicitly covered by retrieved skills (e.g., 08:45 vs. 08:59), use the default logic from HT-ht03-h07.  
- If the lead guest has visited the city before (condition e is false), it does not affect the selection for condition a.  
- The default hotel selection is not explicitly defined in the retrieved skills but must align with the first true condition.  

Current observations and environment feedback always override this skill.