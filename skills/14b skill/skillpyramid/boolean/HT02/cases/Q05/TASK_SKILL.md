# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on a sequence of conditions related to meeting times, intercity transport, consecutive nights, arrival times, first visits, and group size.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. Use the first true condition to determine the hotel mapping. If no conditions are true, use the default.

## Retrieved Lessons
- **ht-ht02-h06**: Maps condition b (train arrival) to Hechuan Hotel. If the lead guest arrives via train (condition b is true), select Hechuan Hotel.
- **ht-ht02-h18**: Maps condition e (first visit) to Songting Hotel. If e is the first true condition, select Songting Hotel.
- **ht-ht02-h19**: Maps conditions c (three consecutive nights) and d (arrival ≥22:00) to Qinglan Hotel. If c or d is true and no higher-priority conditions apply, select Qinglan Hotel.

## Execution Checklist
1. **Evaluate condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. In this case, the meeting starts at 08:30, so **a is true**.
2. **If a is true**: According to the task structure, this condition would map to a specific hotel. However, no retrieved skill explicitly defines this mapping. If a is the first true condition, the hotel is determined by company policy, but this is not specified in the retrieved skills.
3. **If a is false**, evaluate **condition b**: Check if the lead guest’s final intercity leg is a train. Here, the lead guest arrives via a high-speed train, so **b is true**. According to **ht-ht02-h06**, this maps to **Hechuan Hotel**.
4. **If b is false**, evaluate **condition c**: Check if the stay includes three consecutive nights. Here, **c is true**. If c is the first true condition, the hotel mapping depends on the specific rules, but **ht-ht02-h19** maps c (with d being false) to Qinglan Hotel.
5. **If c is false**, evaluate **condition d**: Check if arrival is at or after 22:00. Here, **d is false** (arrival at 19:30), so skip.
6. **If d is false**, evaluate **condition e**: Check if it’s the lead guest’s first visit. Here, **e is true**. According to **ht-ht02-h18**, this maps to **Songting Hotel**.
7. **If e is false**, evaluate **condition f**: Check if at least two people are traveling. Here, **f is false** (only the lead guest is traveling).
8. **If all conditions are false**, use the default hotel, which is not explicitly defined in the task but typically maps to one of the four options.

## Cautions
- **Condition a’s mapping is unclear**: No retrieved skill defines the hotel for condition a (early meeting). This may require additional policy clarification.
- **Order of evaluation is critical**: Conditions must be evaluated strictly in the order a → b → c → d → e → f. Skipping or rearranging conditions may lead to incorrect selections.
- **Default hotel ambiguity**: If no conditions are true, the default hotel is not specified in the task, so it may default to Songting Hotel or require external policy input.

Current observations and environment feedback always override this skill.