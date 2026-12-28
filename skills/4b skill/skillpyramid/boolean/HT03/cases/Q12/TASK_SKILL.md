# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel conditions, prioritizing the first true condition among a, b, c, d, e, f. Specifically, when the lead guest arrives by train (condition b) and it is the first true condition, select Songting Hotel. If the meeting starts before 09:00 (condition a) is the first true condition, select Qinglan Hotel.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (train arrival), c (nights), d (arrival time), e (first visit), f (number of travelers).
2. If condition a is true (meeting before 09:00), select Qinglan Hotel.
3. If condition b is true (train arrival) and is the first true condition, select Songting Hotel.
4. If other conditions are true, apply their respective rules.

## Retrieved Lessons
- **HT-ht03-h07**: When condition a is true, select Qinglan Hotel.
- **train-arrival-songting-selection**: When condition b is true, select Songting Hotel.
- **HT-ht03-h17**: Prioritize condition b if it is the first true condition.

## Execution Checklist
1. **Check condition a**: If the lead guest's meeting starts before 09:00 (e.g., 08:30), condition a is true. Select Qinglan Hotel.
2. **Check condition b**: If the lead guest arrives by train (e.g., high-speed train), condition b is true. If condition a is false, select Songting Hotel.
3. **Check condition d**: If arrival is after 22:00, condition d is true. If condition b is true, select Songting Hotel.
4. **Check condition e**: If this is the first visit, condition e is true. If earlier conditions are false, consider this.
5. **Check condition f**: If at least two travelers, condition f is true. If earlier conditions are false, consider this.

## Cautions
- Ensure the arrival time (19:30) and meeting time (08:30) are accurately assessed.
- Prioritize condition a if true, as it overrides other conditions.
- If condition b is true but condition a is also true, condition a takes precedence.
- Always verify that the selected hotel aligns with the first true condition.