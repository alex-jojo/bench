# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival method, meeting time, and booking duration.

## Possible Strategies
Evaluate the conditions in order (a, b, c) to determine the hotel. If none apply, use the default. Conditions consider meeting timing, arrival method, and booking duration.

## Retrieved Lessons
- HT-ht05-h01: Prioritizes train arrivals (condition b) over other conditions.
- HT-ht05-h06: Uses meeting time (condition a) and train arrival (condition b) with train arrivals prioritized.
- HT-ht05-h18: Selects Hechuan Hotel when a meeting starts before 09:00 (condition a) or when the lead guest arrives by train (condition b), with train arrival taking precedence.

## Execution Checklist
1. **Check Condition a (Meeting Start Time):**  
   - The meeting starts strictly before 09:00 on the morning after check-in.  
   - **False** in this scenario (meeting starts at 09:00).

2. **Check Condition b (Arrival Method):**  
   - The lead guest's final intercity leg is a train (condition b is true).  
   - **False** in this scenario (arrival by coach).

3. **Check Condition c (Booking Duration):**  
   - The booking covers at least three consecutive nights.  
   - **True** in this scenario (3 consecutive nights).

4. **Check Condition d (Arrival Timing):**  
   - Arrival at or after 22:00 on the check-in date.  
   - **True** in this scenario (arrival at 22:00).

5. **Check Condition e (First Visit):**  
   - This is the lead guest's first visit to the destination city.  
   - **True** in this scenario.

6. **Check Condition f (Group Size):**  
   - At least two people are on the trip.  
   - **True** in this scenario.

## Cautions
- Ensure conditions are evaluated in order. Prioritize train arrivals over other methods.  
- Confirm booking duration and arrival timing match the criteria.  
- If all conditions are false, use the default hotel selection logic.  

Current observations and environment feedback always override this skill.