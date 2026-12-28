# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation, meeting times, and group size.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and apply the first true condition. If all are false, use the default. The conditions involve meeting time, transportation type, stay duration, arrival time, first visit, and group size.

## Retrieved Lessons
- **HT-ht08-h19**: Select Hechuan Hotel when the lead guest's first meeting starts before 09:00 on the day after check-in and this is their first visit to the city.
- **hotel-selection-condition-priority**: Prioritize conditions a, b, c in order. If condition b (train arrival) is true, choose Yunbo Hotel. If condition a (meeting before 09:00) is true, choose Hechuan Hotel.
- **HT-ht08-h20**: Prioritize condition d (arrival after 22:00) when applicable.
- **HT-ht08-h09**: Evaluate conditions a, b, c, d in order, with condition b (train arrival) taking precedence.

## Execution Checklist
1. **Check meeting time**: The first meeting is at 14:00 on the day after check-in. Since this is after 09:00, **condition a is false**.
2. **Determine transportation type**: The lead guest's final intercity leg is a flight, not a train. **Condition b is false**.
3. **Verify stay duration**: The trip covers only one night. **Condition c is false**.
4. **Assess arrival time**: Arrival is at 20:40, which is before 22:00. **Condition d is false**.
5. **Confirm first visit**: The lead guest is visiting the city for the first time. **Condition e is true**.
6. **Check group size**: There are 3 travelers. **Condition f is true**.

Since conditions a, b, and c are all false, the default (Qinglan Hotel) is selected.

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d).
- The default (Qinglan Hotel) is used only when all conditions (a, b, c) are false.
- Verify that all facts (a-f) are applied exactly once.
- If the lead guest's transportation is a train, condition b takes precedence over other conditions.