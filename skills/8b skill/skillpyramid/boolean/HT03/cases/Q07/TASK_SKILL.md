# Hotel Selection by Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct hotel based on train arrival (condition b) and trip parameters, prioritizing condition-specific overrides while respecting feedback from historical observations.

## Possible Strategies
1. **Check train arrival (condition b)**: Since the lead guest arrives via intercity train, condition b = true. This overrides other conditions due to its priority in the evaluation order.
2. **Verify meeting timing (condition a)**: The first meeting starts at 09:10, which is after 09:00, so condition a = false.
3. **Evaluate stay duration (condition c)**: The trip includes 5 consecutive nights, so condition c = true. However, condition b is evaluated first and takes precedence.
4. **Check arrival time (condition d)**: The lead guest arrives at 21:15, which is before 22:00, so condition d = false.
5. **First visit (condition e)**: The lead guest is visiting for the first time, so condition e = true. However, this is secondary to condition b.
6. **Group size (condition f)**: The lead guest is traveling alone, so condition f = false.

## Retrieved Lessons
- **Train Arrival Priority**: When condition b = true (train arrival), **Yunbo Hotel** is selected as per the train-arrival-hotel-selector skill. Historical feedback (HT-ht03-h14) rules out Qinglan Hotel for train arrivals, reinforcing this choice.
- **Condition Overriding**: If multiple conditions are true, condition b overrides others (e.g., HT-ht03-h15 confirms this by ruling out Yunbo when a and b are both true, but in this case, a is false).
- **Default Fallback**: If all conditions are false, the default is **Songting Hotel**, but this scenario does not apply here.

## Execution Checklist
- **Confirm train arrival**: Verify the lead guest's intercity leg is a train (condition b = true).  
- **Check meeting timing**: Ensure the first meeting starts after 09:00 (condition a = false).  
- **Evaluate stay duration**: Confirm the trip spans at least three consecutive nights (condition c = true).  
- **Check arrival time**: Ensure arrival is before 22:00 (condition d = false).  
- **First visit status**: Note the lead guest's first-time visit (condition e = true).  
- **Group size**: Confirm only one person is on the trip (condition f = false).  

## Cautions
- **Avoid Yunbo Hotel** if condition a (meeting before 09:00) is true, as historical feedback (HT-ht03-h15) rules it out in such cases.  
- **Do not override condition b** with other conditions like c (three nights) or e (first visit).  
- **Use default (Songting Hotel)** only if all conditions are false, which is not the case here.  

Current observations and environment feedback always override this skill.