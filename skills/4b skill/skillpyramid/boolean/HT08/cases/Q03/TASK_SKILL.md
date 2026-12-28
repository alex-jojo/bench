# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, considering the trip itinerary and conditions.

## Possible Strategies
Evaluate conditions a, b, c, and d in order. If a condition is met, select the corresponding hotel. Otherwise, use the default. Priority is given to the first true condition in the order of a → b → c → d.

## Retrieved Lessons
- **hotel-selection-condition-priority**: Use the first true condition (a, b, c, d) in order. If condition a is true, select Hechuan Hotel. If condition b is true, select Yunbo Hotel. If condition c is true, select Songting Hotel. If condition d is true, select Qinglan Hotel. Default is Qinglan Hotel if none apply.
- **HT-ht08-h19**: Select Hechuan Hotel when the lead guest's first meeting starts before 09:00 on the day after check-in and this is their first visit to the city.

## Execution Checklist
1. **Check Condition a**: Is the meeting before 09:00 on the day after check-in?  
   - **Yes**: Select **Hechuan Hotel**.  
   - **No**: Proceed to check condition b.  

2. **Check Condition b**: Is the lead guest's final intercity leg a train?  
   - **Yes**: Select **Yunbo Hotel**.  
   - **No**: Proceed to check condition c.  

3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - **Yes**: Select **Songting Hotel**.  
   - **No**: Proceed to check condition d.  

4. **Check Condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - **Yes**: Select **Qinglan Hotel**.  
   - **No**: Use the default **Qinglan Hotel**.  

5. **Check Condition e**: Is this the lead guest's first visit to the city?  
   - **Yes**: Apply HT-ht08-h19 logic (Hechuan Hotel if condition a is true).  
   - **No**: Proceed with standard condition evaluation.  

6. **Check Condition f**: Are there at least two people on the trip?  
   - **Yes**: Proceed with standard condition evaluation.  
   - **No**: Use default **Qinglan Hotel**.  

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d).  
- Verify that all facts (a, b, c, d, e, f) are correctly applied.  
- If condition a is true but e is false, prioritize condition a over e.  
- If the lead guest is not visiting the city for the first time, HT-ht08-h19 is not applicable.  
- Always confirm the first true condition in the evaluation order.  
- Current observations and environment feedback always override this skill.