# Hotel Selection Based on Train Arrival and Nights

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy, considering the lead guest's arrival method, booking duration, and meeting schedule.

## Possible Strategies
1. **Evaluate conditions in order**: Check if condition a (meeting starts at 08:59) is true. If so, select Hechuan Hotel.  
2. **Train arrival (condition b)**: If the lead guest arrives by train, select Hechuan Hotel.  
3. **Three consecutive nights (condition c)**: If the booking covers at least three nights, delegate to shared logic.  
4. **Default**: If none of the above conditions apply, use the default hotel selection.

## Retrieved Lessons
- **HT-ht11-h15**: Selects Hechuan Hotel when condition a (meeting at 08:59) is true.  
- **HT-ht11-h20**: Selects Hechuan Hotel when condition b (train arrival) is true.  
- **hechuan-hotel-selection-based-on-c-or-b**: Selects Hechuan Hotel if either condition c (three nights) or b (train) is true.

## Execution Checklist
- **Check condition a**: Meeting starts at 08:59 on the day after check-in.  
- **Check condition b**: Lead guest arrives by train (conventional passenger train).  
- **Check condition c**: Booking covers at least three consecutive nights.  
- **Check condition d**: Arrival time is at or after 22:00 on check-in date.  
- **Check condition e**: This is the lead guest's first visit to the destination.  
- **Check condition f**: At least two people are on the trip.  

## Cautions
- **Condition order matters**: Evaluate conditions in the specified order (a → b → c).  
- **Arrival time cutoff**: Ensure the hotel arrival is at or after 22:00 if condition d is relevant.  
- **Group size**: Confirm at least two people are on the trip (condition f).  
- **First visit status**: If condition e is true, adjust selection logic accordingly.  

Current observations and environment feedback always override this skill.