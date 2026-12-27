# Hotel Selector Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel to book based on the company's travel policy, considering conditions related to arrival time, meeting times, and transportation methods.

## Possible Strategies
Evaluate the conditions in order: a (meeting time), b (transportation method), c (stay duration), and default (d) if none are met. Use the first true condition to select the hotel. If condition d (arrival after 22:00) is true and overrides condition a (meeting before 09:00), select Hechuan Hotel.

## Retrieved Lessons
- **HechuanHotelSelector**: Selects Hechuan Hotel when condition d (arrival after 22:00) overrides condition a (meeting before 09:00).
- **HT-ht12-h01**: Prioritizes conditions based on arrival time and meeting time.
- **HotelSelectionWithConditionPriority**: Ensures conditions are evaluated in order with overrides.

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - The meeting starts at 08:20, which is before 09:00 → **a is true**.  
   - However, the arrival time is 23:10 (after 22:00) → **d is true**.  
   - Since **d overrides a**, select **Hechuan Hotel**.  

2. **Check Condition b**: Lead guest arrives by train (true for train, false for bus, flight, or car).  
   - Arrival by train → **b is true**, but **d is already true** and overrides this.  

3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - The trip is for 2 nights → **c is false**.  

4. **Default (Condition d)**: Arrival at or after 22:00 on check-in date.  
   - Arrival at 23:10 → **d is true**, and it is the first true condition after overriding a.  

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d).  
- If condition d overrides a, prioritize d even if a is true.  
- Verify all facts (a-f) are used exactly once across conditions.  
- Current observations and environment feedback always override this skill.