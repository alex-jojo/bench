# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the lead guest's train arrival and meeting timing, following the company's travel policy.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition b). 
2. Verify the meeting time (condition a) and stay duration (condition c) to ensure they do not override condition b.
3. Use the default if no conditions are met.

## Retrieved Lessons
- **HT-ht02-h14**: Select Hechuan Hotel when condition b (train arrival) is true and is the first valid condition.
- **HT-ht02-h01**: Use Songting Hotel if condition a (meeting before 09:00) is true and evaluated first.
- **HT-ht02-h18**: Default to Qinglan Hotel if no conditions are met.

## Execution Checklist
1. **Check condition b**: The lead guest's final intercity leg is a high-speed train (true). 
2. **Check condition a**: The meeting starts at 09:30, which is after 09:00 → condition a is false.
3. **Check condition c**: The stay is for one night → condition c is false.
4. **Check condition d**: Arrival at 19:30 (before 22:00) → condition d is false.
5. **Check condition e**: The lead guest has visited the city before → condition e is false.
6. **Check condition f**: Only the lead guest is traveling → condition f is false.
7. **Evaluate conditions in order**: Condition b is the first true condition → select Hechuan Hotel.

## Cautions
- Ensure the final intercity leg is indeed a train and the meeting time is correctly evaluated.
- Avoid conflicts with stay duration requirements (condition c) if the stay is shorter than three nights.
- The default (Qinglan Hotel) applies only if all conditions are false, which is not the case here.

Current observations and environment feedback always override this skill.