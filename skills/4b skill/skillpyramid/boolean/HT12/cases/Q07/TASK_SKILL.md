# Hotel Selector Based on Arrival and First Visit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on condition evaluation order, with condition d (arrival after 22:00) overriding condition a (meeting before 09:00) when both are true. 

## Possible Strategies
Evaluate conditions in sequence: a → b → c → d → e → f. If condition d is true and is the first true condition, select Hechuan Hotel. If condition e (first visit) is true and d is false, select Hechuan Hotel. Otherwise, follow the default rule.

## Retrieved Lessons
- **HechuanHotelSelector**: Prioritizes d (arrival after 22:00) over a (meeting before 09:00) when both are true. 
- **HotelSelectionWithConditionPriority**: Ensures condition evaluation order and override rules are applied correctly.

## Execution Checklist
1. Check if the lead guest arrives after 22:00 (condition d).  
   - Arrival time: 23:10 → **d is true**.  
2. Check if the lead guest's first meeting starts before 09:00 (condition a).  
   - Meeting time: 09:10 → **a is false**.  
3. Since d is true and is the first true condition, select **Hechuan Hotel**.  
4. Confirm that condition e (first visit) is true but is not the first true condition, so it does not override d.  

## Cautions
- Always evaluate conditions in the specified order (a → b → c → d → e → f).  
- If d is true and is the first true condition, Hechuan Hotel is selected regardless of other conditions.  
- If all conditions are false, default to Qinglan Hotel.  

Current observations and environment feedback always override this skill.