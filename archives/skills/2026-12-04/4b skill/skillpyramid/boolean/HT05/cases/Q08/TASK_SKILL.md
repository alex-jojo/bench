# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on conditions related to meeting times, arrival methods, and booking duration.

## Possible Strategies
Evaluate the conditions in order: a (meeting time), b (arrival method), c (booking duration), and d (arrival timing). The first true condition determines the hotel. If all are false, use the default. Conditions relate to meeting times, arrival method, booking duration, and arrival timing.

## Retrieved Lessons
- HT-ht05-h06: Prioritizes train arrivals (condition b) over meeting time (condition a).
- HT-ht05-h01: Uses arrival timing (condition d) and booking duration (condition c) when train arrival is not applicable.
- HT-ht05-h15: Selects Songting Hotel when meeting starts before 09:00 and arrival is not by train.

## Execution Checklist
1. **Check Condition a**: Is the meeting start time strictly before 09:00 on the morning after check-in?  
   - **False** (meeting starts at 09:00).
2. **Check Condition b**: Is the lead guest's final intercity leg by train?  
   - **False** (arrival by coach).
3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - **True** (3 nights).
4. **Check Condition d**: Is the hotel arrival at or after 22:00 on the check-in date?  
   - **True** (arrival at 22:00).
5. **Check Condition e**: Is this the lead guest's first visit to the destination?  
   - **False** (visited before).
6. **Check Condition f**: Are there at least two people on the trip?  
   - **True** (2 travelers).

## Cautions
- Conditions must be evaluated in order: a → b → c → d.
- Correctly interpret arrival timing and meeting start times.
- If the first true condition is c (three nights), use the default hotel selection logic when no specific condition applies.
- Ensure the selected hotel aligns with the company's travel policy and available options.

Current observations and environment feedback always override this skill.