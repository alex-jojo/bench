# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the lead guest's intercity travel mode (train) and arrival timing, applying the company's policy conditions.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). 
2. If condition b is true, select Hechuan Hotel.
3. If condition b is false, check condition a (meeting before 09:00) and apply the appropriate rule.

## Retrieved Lessons
- **HT-ht02-h14**: Select Hechuan Hotel when the lead guest arrives by train (condition b is true) and condition a is false.
- **HT-ht02-h01**: Select Songting Hotel when condition a is true (meeting before 09:00).

## Execution Checklist
1. **Check condition a**: 
   - The lead guest's first meeting starts at 09:10 on the day after check-in. 
   - Since 09:10 is after 09:00, condition a is **false**.
2. **Check condition b**: 
   - The lead guest arrives by intercity train, so condition b is **true**.
3. **Check condition d** (arrival time): 
   - The lead guest arrives at 23:10, which is after 22:00, so condition d is **true**.
4. **Check condition e** (first visit): 
   - The lead guest is visiting the city for the first time, so condition e is **true**.
5. **Check condition f** (group size): 
   - The lead guest is traveling alone, so condition f is **false**.

## Cautions
- Prioritize condition b over other conditions when the lead guest arrives by train.
- Ensure condition a is checked first. If condition a is false, proceed to condition b.
- If condition b is true and not overridden by condition a, select Hechuan Hotel.
- The arrival time (23:10) meets the 22:00 cutoff for condition d, but condition b takes precedence.
- The lead guest's first visit (condition e) is true, but it does not override condition b.
- The group size (condition f) is false, so it does not affect the selection.

Current observations and environment feedback always override this skill.