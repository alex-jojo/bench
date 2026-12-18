# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on trip conditions, prioritizing meeting timing (a), arrival timing (d), and prior visit status (e) in order. 

## Possible Strategies
1. **Evaluate Condition a**: Check if the first meeting occurs strictly before 09:00 on the day after check-in. 
2. **Evaluate Condition d**: Confirm if arrival is at or after 22:00 on the check-in date or 00:20 the following day. 
3. **Evaluate Condition e**: Verify if this is the lead guest's first visit to the city. 

## Retrieved Lessons
- **HT-ht03-h09**: If condition **a** (pre-09:00 meeting) is true, the required hotel is **Songting Hotel**. 
- **HT-ht03-h15**: When **a** is true, **Yunbo Hotel** is invalid. 
- **train-arrival-hotel-selector**: Irrelevant here since the lead guest arrives via flight (b = false). 

## Execution Checklist
1. **Check Meeting Time (a)**: The first meeting is at 08:45, satisfying **a** = true. 
2. **Check Arrival Timing (d)**: Arrival is at 00:20 on the day after check-in, satisfying **d** = true. 
3. **Check Prior Visit (e)**: The lead guest has visited before, so **e** = false. 
4. **Condition Order**: Evaluate **a** first. Since **a** is true, select **Songting Hotel**. 

## Cautions
- Avoid **Yunbo Hotel** when **a** is true. 
- Flight arrivals (b = false) do not trigger train-specific policies. 
- Ensure **a** takes priority over other conditions when true. 

Current observations and environment feedback always override this skill.