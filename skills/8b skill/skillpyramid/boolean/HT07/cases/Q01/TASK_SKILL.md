# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions in strict priority order (a > b > c > d > e > f) and mapping the first true condition to its corresponding hotel option.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in.  
   - **True**: Select the hotel mapped to condition a.  
   - **False**: Proceed to condition b.  
2. **Evaluate Condition b**: Confirm if the lead guest's final intercity leg is a train (true for train, false for flight/bus/car).  
   - **True**: Select the hotel mapped to condition b.  
   - **False**: Proceed to condition c.  
3. **Evaluate Condition c**: Verify if the booking covers at least three consecutive nights.  
   - **True**: Select the hotel mapped to condition c.  
   - **False**: Proceed to condition d.  
4. **Evaluate Condition d**: Check if the arrival time is at or after 22:00 on the check-in date.  
   - **True**: Select the hotel mapped to condition d.  
   - **False**: Proceed to condition e.  
5. **Evaluate Condition e**: Determine if this is the lead guest's first visit to the destination.  
   - **True**: Select the hotel mapped to condition e.  
   - **False**: Proceed to condition f.  
6. **Evaluate Condition f**: Confirm if at least two people are on the trip.  
   - **True**: Select the hotel mapped to condition f.  
   - **False**: Default to Qinglan Hotel.  

## Retrieved Lessons
- **Condition a (Meeting Time)**: The first meeting starts at 08:20, which is strictly before 09:00, making condition a **true**.  
- **Condition b (Train Arrival)**: The lead guest arrives by train, making condition b **true**, but condition a takes priority.  
- **Condition c (Consecutive Nights)**: The trip spans 5 consecutive nights, making condition c **true**, but condition a is already true.  
- **Condition d (Arrival Time)**: The arrival is at 23:10, which is after 22:00, making condition d **true**, but condition a is already true.  
- **Condition e (First Visit)**: The lead guest has visited before, making condition e **false**.  
- **Condition f (Group Size)**: At least two people are on the trip, making condition f **true**, but condition a is already true.  

## Execution Checklist
1. **Verify Condition a**: Confirm the meeting starts at 08:20 (before 09:00).  
2. **Check Condition b**: Confirm the lead guest arrives by train.  
3. **Confirm Condition c**: Verify the trip duration (5 nights).  
4. **Check Condition d**: Confirm arrival time (23:10).  
5. **Determine Condition e**: Check if this is the lead guest's first visit.  
6. **Verify Condition f**: Confirm group size (at least two people).  
7. **Map to Hotel**: If condition a is true, select the hotel mapped to a. If all conditions are false, default to Qinglan Hotel.  

## Cautions
- **Priority Order**: Conditions must be evaluated in strict order (a > b > c > d > e > f).  
- **Train Arrival (b)**: Only applies if all higher-priority conditions (a) are false.  
- **Arrival Time (d)**: Only matters if earlier conditions (a-c) are false.  
- **First Visit (e) and Group Size (f)**: Only checked as fallbacks.  
- **Default Hotel**: Qinglan Hotel is only used if all conditions are false.  

Current observations and environment feedback always override this skill.