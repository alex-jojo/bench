# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, evaluating conditions related to arrival time, transportation mode, and meeting schedules.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and apply the first true condition. If all three are false, use the default. Conditions include meeting time, transportation type, and stay duration.

## Retrieved Lessons
- HT-ht09-h01: Train arrival requires Hechuan Hotel.
- HT-ht09-h06: Condition-based selection with priority to meeting time (a) and train arrival (b).
- YunboHotelSelector: Select Yunbo Hotel when meeting starts before 09:00 (condition a).

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - The meeting is at 08:45, which is before 09:00 → **Condition a is true**.  
   - Select **Yunbo Hotel** as per the first true condition.  

2. **Check Condition b**: Lead guest arrives by train.  
   - The lead guest's route is a flight, not a train → **Condition b is false**.  

3. **Check Condition c**: Booking covers at least three consecutive nights.  
   - The trip is for one night → **Condition c is false**.  

4. **Check Condition d**: Hotel arrival at or after 22:00.  
   - Arrival is at 20:40 → **Condition d is false**.  

5. **Check Condition e**: First visit to the destination.  
   - Lead guest has visited before → **Condition e is false**.  

6. **Check Condition f**: At least two people on the trip.  
   - Only the lead guest is traveling → **Condition f is false**.  

Since **Condition a is true**, the hotel is selected based on the meeting time criteria.

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify that all facts are applied correctly, especially arrival time and transportation mode.  
- If the meeting time is exactly 09:00, condition a is false.  
- If the lead guest's arrival method is a train, override the default to Hechuan Hotel.  
- The default (Qinglan Hotel) is only used when all conditions are false.  

Current observations and environment feedback always override this skill.