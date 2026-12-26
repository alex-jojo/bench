# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy by evaluating conditions a, b, c in order, and using the default if none are met.

## Possible Strategies
Evaluate the conditions in the specified order (a → b → c). If any condition is true, select the corresponding hotel. If none are true, use the default hotel.

## Retrieved Lessons
- HT-ht12-h12: Selects Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht12-h15: Selects Songting Hotel when condition b (train arrival) is true.
- HT-ht12-h19: Selects Songting Hotel when conditions d (arrival after 22:00) and c (three-night stay) are true, with f (at least two people) false.
- ConditionEvaluator: Evaluates conditions in order and selects the first true condition.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - In this case, the meeting starts at 09:00, so **a is false**.

2. **Check condition b**: Lead guest arrives by train.  
   - The lead guest arrives by coach, so **b is false**.

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The booking is for three nights, so **c is true**.

4. **Select hotel for condition c**:  
   - Since **c is true**, the hotel associated with condition c is selected.  
   - Based on the retrieved skills, **Hechuan Hotel** is the default for condition c.

5. **Verify conditions**:  
   - Ensure that conditions are evaluated in the correct order (a → b → c).  
   - Confirm that the hotel matches the first true condition in the priority order.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).  
- If conditions a, b, or c are not met, use the default hotel.  
- The default hotel is only applicable when none of the conditions are true.  
- The selection of the hotel for condition c is based on the retrieved skills, which may vary depending on additional factors not explicitly specified in the problem.  
- Always prioritize the first true condition in the priority order.  
- If the lead guest is traveling alone (f is false), use HT-ht12-h19 for Songting Hotel.  
- If the lead guest has visited the city before (e is true), use the default hotel.  

Current observations and environment feedback always override this skill.