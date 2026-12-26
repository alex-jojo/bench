# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the lead guest's travel conditions, including arrival method, meeting times, and booking duration.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any is true, select the corresponding hotel. If none apply, use the default (d). Conditions prioritize a > b > c > default.

## Retrieved Lessons
- HT-ht03-h15: If condition a (meeting before 09:00) is true, select Songting Hotel. If condition b (train arrival) is also true, delegate to train-arrival-hotel-selection.
- train-arrival-hotel-selection: If condition b (train arrival) is true, select Hechuan Hotel.
- HT-ht03-h03: If condition b (train arrival) is true, delegate to train-arrival-hotel-selection.
- HT-ht03-h01: If condition b (train arrival) is true, delegate to train-arrival-hotel-selection.

## Execution Checklist
1. **Check condition a**: Does the meeting start strictly before 09:00 on the day after check-in?  
   - Yes (08:59 is true) → Select **Songting Hotel**.  
   - No → Proceed to check condition b.  

2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - Yes (conventional passenger train) → Delegate to `train-arrival-hotel-selection` (Hechuan Hotel).  
   - No → Proceed to check condition c.  

3. **Check condition c**: Does the booking cover at least three consecutive nights?  
   - Yes (3 nights) → Proceed to check condition d.  
   - No → Use default (Hechuan Hotel).  

4. **Check condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - No (21:59 is false) → Use default (Hechuan Hotel).  
   - Yes → Proceed to check condition e.  

5. **Check condition e**: Is this the lead guest's first visit to the destination city?  
   - No (visited before) → Use default (Hechuan Hotel).  
   - Yes → Select based on other criteria.  

6. **Check condition f**: Are at least two people on the trip?  
   - No (only lead guest) → Use default (Hechuan Hotel).  
   - Yes → Proceed to other criteria.  

## Cautions
- Conditions must be evaluated in strict order (a > b > c > default).  
- If condition a is true, it overrides conditions b, c, d, e, f.  
- If condition b is true, it overrides conditions c, d, e, f.  
- Default (Hechuan Hotel) is only used if all conditions are false.  
- Current observations and environment feedback always override this skill.