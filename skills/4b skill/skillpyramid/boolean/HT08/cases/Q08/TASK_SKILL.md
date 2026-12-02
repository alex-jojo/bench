# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation mode, meeting times, and trip details.

## Possible Strategies
Evaluate conditions in order (a, b, c) and apply the first true condition. If none are true, use the default. Conditions involve meeting time, transportation mode, stay duration, arrival time, first visit status, and group size.

## Retrieved Lessons
- HT-ht08-h18: Default hotel selection based on arrival time and first visit status.
- train-arrival-to-yunbo-hotel: Prioritize Yunbo Hotel for train arrivals.
- HT-ht08-h10: Select Hechuan Hotel for first visit and arrival time.
- HT-ht08-h13: Delegate to train arrival rule for train arrivals.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in.  
   - The lead guest's meeting starts at 08:20, which is before 09:00 → **Condition a is true**.  
   - **Use the hotel based on condition a** (if applicable).  

2. **Check condition b**: Lead guest arrives by train (condition b is true for trains).  
   - The lead guest arrives by train → **Condition b is true**.  
   - **Delegate to train-arrival-to-yunbo-hotel skill** (Yunbo Hotel).  

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The trip is for 5 nights → **Condition c is true**.  
   - **Not required if condition b is already true**.  

4. **Default**: If none of the conditions are true, use the default (Hechuan Hotel for first visit and arrival after 22:00).  
   - The lead guest is visiting for the first time (e is true) and arrives after 22:00 (d is true).  

## Cautions
- Ensure conditions are evaluated in order (a → b → c).  
- Verify arrival time, transportation mode, and stay duration accurately.  
- Use retrieved skills for train arrival and default rules.  
- Current observations and environment feedback always override this skill.  

Current observations and environment feedback always override this skill.